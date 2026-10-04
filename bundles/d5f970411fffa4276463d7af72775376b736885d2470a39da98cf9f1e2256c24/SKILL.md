---
name: improve-aio
description: Run an exhaustive project improvement pass with independent skill assessments, a reconciled portfolio, and verified local changes. Use only when explicitly invoked.
---

# Improve AIO

Deliver a complete improvement portfolio and carry every compatible, authorized work package through implementation and verification. Account for every applicable installed skill, including overlapping methods.

## Invocation

The main thread launches exactly one fresh coordinator with the repository path, full user request, constraints, this skill path, and `IMPROVE_AIO_COORDINATOR=1`. It remains an invocation shell: child skill bodies, catalog classification, worker dispatch, and raw reports belong to the delegated roles.

When the coordinator marker is present, read [references/coordinator.md](references/coordinator.md) and run that workflow without launching another coordinator. Read [references/improvement-map.md](references/improvement-map.md) when classifying the catalog; it is a family coverage aid, not a fixed allowlist.

Workers marked `IMPROVE_AIO_CHILD=1` assess their assigned skill within the supplied authority. They must not invoke Improve AIO or an aggregate that can recurse into it.

## Authority and completion

Use `assess` for findings only, `plan` for an implementation-ready program, and `implement` for local changes; default to `implement` for an unqualified invocation. Carry forward authority already granted by the user. Local implementation does not itself authorize commits, publishing, deployment, paid services, or external communication.

The first implementation or a set of launched workers is not completion. Continue until every selected skill has a validated terminal result, every source candidate has a disposition, and every selected work package has an execution and verification result. Preserve a durable checkpoint with exact pending IDs if the host prevents continuation.

For a reconciled run, deliver the complete portfolio, including unresolved findings and feature proposals, in the first final response with links to its evidence and accounting artifacts. An `INCOMPLETE` checkpoint instead reports finished work and exact pending IDs without synthesizing an unfinished assessment. Use the coordinator's status rules to distinguish complete work, accounted limitations, and unfinished work.
