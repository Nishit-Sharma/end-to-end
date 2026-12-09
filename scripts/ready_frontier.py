#!/usr/bin/env python3
"""Read-only readiness snapshot for a dependency graph; never launches workers.

JSON schema: {"items": [{"id": "build", "requires": [], "state": "pending",
"resources": ["device"]}], "held_resources": []}. States: pending, running,
produced (worker output, not accepted integration), accepted, blocked.
Accepted means required integration/checks passed; this script cannot prove it.
Running items reserve their resources. held_resources lists other unavailable
resources. Ready items may conflict with each other: dispatch must claim them
atomically through the host or select disjoint work. No permission is granted.
"""
import argparse
import json
from pathlib import Path
import sys
import unittest

STATES = {'pending','running','produced','accepted','blocked'}


def frontier(plan):
    if not isinstance(plan, dict) or not isinstance(plan.get('items'), list):
        raise ValueError('Expected an object with items array')
    items, by_id = plan['items'], {}
    held = plan.get('held_resources', [])
    if not isinstance(held, list) or any(not isinstance(x,str) or not x.strip() for x in held):
        raise ValueError('held_resources must be a list of nonempty strings')
    for item in items:
        if not isinstance(item,dict):
            raise ValueError('Each item must be an object')
        key=item.get('id')
        if not isinstance(key,str) or not key.strip() or key in by_id:
            raise ValueError('Item IDs must be nonempty and unique')
        if not isinstance(item.get('state'),str) or item['state'] not in STATES:
            raise ValueError(f'{key}: invalid state')
        for field in ('requires','resources'):
            values=item.get(field,[])
            if not isinstance(values,list) or any(not isinstance(v,str) or not v.strip() for v in values):
                raise ValueError(f'{key}: {field} must contain nonempty strings')
            if len(set(values)) != len(values):
                raise ValueError(f'{key}: duplicate {field}')
        by_id[key]=item
    for key,item in by_id.items():
        for dep in item.get('requires',[]):
            if dep not in by_id:
                raise ValueError(f'{key}: missing prerequisite {dep}')
    visiting,done=set(),set()
    def visit(key):
        if key in visiting:raise ValueError(f'Dependency cycle through {key}')
        if key in done:return
        visiting.add(key)
        for dep in by_id[key].get('requires',[]):visit(dep)
        visiting.remove(key);done.add(key)
    for key in by_id:visit(key)
    occupied=set(held);running_owners={}
    for key,item in by_id.items():
        unresolved=[dep for dep in item.get('requires',[]) if by_id[dep]['state']!='accepted']
        if item['state'] in {'running','produced','accepted'} and unresolved:
            raise ValueError(f'{key}: {item["state"]} before prerequisite acceptance: {unresolved}')
        if item['state']=='running':
            for resource in item.get('resources',[]):
                if resource in occupied:
                    raise ValueError(f'{key}: running resource conflict: {resource}')
                occupied.add(resource);running_owners[resource]=key
    ready,waiting=[],{}
    for key,item in by_id.items():
        if item['state']=='accepted':continue
        reasons=[]
        if item['state']!='pending':reasons.append('state:'+item['state'])
        reasons.extend('prerequisite:'+dep for dep in item.get('requires',[]) if by_id[dep]['state']!='accepted')
        reasons.extend('resource:'+res for res in item.get('resources',[]) if res in occupied and running_owners.get(res)!=key)
        if reasons:waiting[key]=reasons
        else:ready.append(key)
    return {'ready':ready,'waiting':waiting,'accepted':[k for k,v in by_id.items() if v['state']=='accepted'],
            'warning':'Snapshot only. Ready candidates can share resources; claim ownership before dispatch.'}


class FrontierTests(unittest.TestCase):
    def item(self,key,requires=None,state='pending',resources=None):
        return {'id':key,'requires':requires or [],'state':state,'resources':resources or []}
    def test_independent_frontier_runs_while_other_chain_blocked(self):
        p={'items':[self.item('a',state='blocked'),self.item('b',['a']),self.item('c')]}
        self.assertEqual(frontier(p)['ready'],['c'])
    def test_produced_is_not_accepted(self):
        p={'items':[self.item('a',state='produced'),self.item('b',['a'])]}
        self.assertEqual(frontier(p)['ready'],[])
        p['items'][0]['state']='accepted'
        self.assertEqual(frontier(p)['ready'],['b'])
    def test_one_accepted_item_unblocks_without_waiting_for_batch(self):
        p={'items':[self.item('a',state='accepted'),self.item('other',state='running'),self.item('b',['a'])]}
        self.assertEqual(frontier(p)['ready'],['b'])
    def test_running_resource_blocks_only_conflicting_lane(self):
        p={'items':[self.item('driver',state='running',resources=['phone']),self.item('ui',resources=['phone']),self.item('docs')]}
        self.assertEqual(frontier(p)['ready'],['docs'])
    def test_external_resource_unavailable(self):
        self.assertEqual(frontier({'items':[self.item('ui',resources=['phone'])],'held_resources':['phone']})['ready'],[])
    def test_conflicting_running_owners_rejected(self):
        with self.assertRaisesRegex(ValueError,'conflict'):
            frontier({'items':[self.item('a',state='running',resources=['x']),self.item('b',state='running',resources=['x'])]})
    def test_missing_dependency(self):
        with self.assertRaisesRegex(ValueError,'missing'):
            frontier({'items':[self.item('a',['missing'])]})
    def test_cycles_and_self_dependency(self):
        for items in [[self.item('a',['a'])],[self.item('a',['b']),self.item('b',['a'])]]:
            with self.assertRaisesRegex(ValueError,'cycle'):frontier({'items':items})
    def test_claimed_accepted_child_of_pending_parent_rejected(self):
        with self.assertRaisesRegex(ValueError,'before prerequisite acceptance'):
            frontier({'items':[self.item('a'),self.item('b',['a'],state='accepted')]})
    def test_malformed_inputs(self):
        for plan in [None,{}, {'items':[self.item('a'),self.item('a')]},{'items':[self.item('a',state='done')]},{'items':[self.item('a',state=[])]},{'items':[self.item('a',state={})]},{'items':[dict(self.item('a'),requires='x')]},{'items':[],'held_resources':[None]}]:
            with self.subTest(plan=plan),self.assertRaises(ValueError):frontier(plan)
    def test_empty_plan_is_empty_not_a_work_claim(self):
        self.assertEqual(frontier({'items':[]})['ready'],[])
    def test_does_not_mutate_input(self):
        p={'items':[self.item('a')]};before=json.dumps(p)
        frontier(p);self.assertEqual(json.dumps(p),before)


if __name__=='__main__':
    if sys.argv[1:]==['--self-test']:
        unittest.main(argv=[sys.argv[0]])
    else:
        parser=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
        parser.add_argument('plan',type=Path)
        args=parser.parse_args()
        try:print(json.dumps(frontier(json.loads(args.plan.read_text())),indent=2))
        except (OSError,ValueError) as error:parser.exit(1,str(error)+'\n')
