# Historical full-skill archive

This is the optional full-collection workflow retained from the October 2026 archive. It is not required for end-to-end. Use it only when deliberately maintaining or restoring the old collection; the current default is in [README.md](README.md).

# Nishit's AI skills

My installed Codex, Cursor, Claude Code, and shared agent skills, saved for use on another computer. This is a private archive of the local copies, including marketplace skills and distinct installed versions.

Start with the [skill catalog](docs/catalog.md). Each entry has a usage page, source location, content digest, dependency notes, and a link to its complete instructions. [inventory.json](inventory.json) records duplicates and versions. [exclusions.json](exclusions.json) explains files and links that were left out.

## Use on another computer

Clone this repository and verify the archive with Python 3. No third-party Python packages are needed.

```sh
gh repo clone Nishit-Sharma/personal-ai-skills
cd personal-ai-skills
python3 tools/skills.py verify
python3 tools/skills.py list --name frontend-aio
```

Choose an entry from the catalog. Preview installation, then apply it.

```sh
python3 tools/skills.py install --tool codex --id codex-f61fe8850d69
python3 tools/skills.py install --tool codex --id codex-f61fe8850d69 --apply
```

To have an agent set up the full collection, use the prompt below. [ARCHIVE_AGENT_SETUP.md](ARCHIVE_AGENT_SETUP.md) gives it the complete procedure, including version choices, dependencies, and checks in each app.

Use `--tool cursor` or `--tool claude` for those apps. Repeat `--id` to select several skills. The installer keeps the package structure and links the chosen skill into the app's discovery directory. It refuses to replace an existing skill that it does not own or to install conflicting versions under the same name.

Read the [installation guide](docs/installation.md) for discovery paths, plugin dependencies, built-ins, Mac-specific paths, and rollback. Many marketplace skills need their original plugin or a connected service. Copying their instructions does not install those tools.

### Give this to an LLM or coding agent

Copy this prompt into a new agent session on the computer you want to set up:

```text
Set up my complete skill collection from the private repository
https://github.com/Nishit-Sharma/personal-ai-skills for Codex, Cursor,
and Claude Code on this computer.

Clone the repository using my authorized personal GitHub account, then
read README.md, ARCHIVE_AGENT_SETUP.md, and the linked installation and sync
guides. Run the archive verification before changing installations.

Account for every inventory entry. Keep the whole archive and every
version. Select compatible active versions for each app, consolidate
exact duplicates, and document conflicting variants. Install all
compatible skills, not only the README's example. Inspect existing
skills first and preserve local changes; do not silently overwrite them.

Use tools/skills.py to preview installation batches before applying
them. Restore original plugins and required runtimes where authorized.
Ask me to complete sign-ins through the apps' normal flows. Do not copy
credentials or chat history, or enable hooks or schedules just because
a skill mentions them. If an app or dependency is unavailable, account
for its affected entries and explain what is needed.

Check skill discovery in fresh sessions of all installed target apps.
Leave a setup report with counts by app, selected versions, retained
alternatives, changed paths, checks, and anything still blocked. Finish
the compatible setup rather than stopping after the first example.
```

Several versions of one skill cannot all be active under one name. Installing the complete collection means preserving every version and accounting for every entry, while choosing compatible versions for active use. Native app tools and service sign-ins may still need setup on the destination computer.

## Share the collection between local apps

The Mac's shared collection lives in `~/.agents/skills`, with distinct alternatives in `~/.agents/skill-variants`. Codex and Cursor discover the shared skills directly. Claude Code has links in `~/.claude/skills` to the shared collection. Existing tool-local skills keep their current choices.

After verifying the archive, preview the complete shared setup and apply it:

```sh
python3 tools/share_skills.py --report /tmp/shared-skill-plan.json
python3 tools/share_skills.py --apply --report /tmp/shared-skill-result.json
```

This copies missing packages from the verified archive into the managed bundle store, adds shared discovery links, and retains distinct variants. It preserves existing skills and does not run skill scripts, enable hooks, or connect services. The [shared setup guide](docs/shared-skills.md) explains choices, host limitations, and checks. Include this step when asking an agent to install the full collection.

## Refresh from installed local copies

Update or edit skills in the usual apps first. Refresh configured marketplaces through their native controls as described in the [sync guide](docs/sync.md#refresh-marketplaces-before-exporting). The export itself does not download plugin updates. Then run this manually on the computer whose installed copies you want to archive.

If plugin updates left broken links, preview and repair them with `python3 tools/repair_links.py` and `python3 tools/repair_links.py --apply` first. The [repair guide](docs/sync.md#repair-broken-local-links-before-exporting) explains the backups and how unavailable aliases are retired.

The October 4 [repair report](docs/link-repair.md) records 433 recovered links, 119 backed-up retirements, and zero remaining dangling links in the checked directories. That snapshot contains 3,303 entries, with shared variants inventoried explicitly.

The latest [manual resync](docs/resync-2026-10-06.md) contains 5,334 entries: 1,018 Codex, 789 Cursor, 1,221 Claude Code, and 2,306 shared registrations. The shared folders represent all 1,096 skill names and all 1,739 distinct skill payloads. It adds manifest-registered marketplace checkouts to discovery, refreshes current local plugin copies, and repairs 296 dangling aliases. Older bundles remain available for rollback. The previous [October 4 resync](docs/resync-2026-10-04.md) remains documented.

```sh
git pull --ff-only
python3 tools/skills.py export
python3 tools/skills.py export --apply
python3 tools/skills.py verify
python3 -m unittest discover -s tools -p 'test_*.py' -v
git status --short
git diff --stat
git add -f bundles
git add inventory.json exclusions.json docs .skills-export.json
git commit -m "Refresh installed local skills"
git push
```

The first export command is a dry run. The exporter reads local files and refreshes the inventory from their current contents. It does not fetch upstream skills or modify the source installations. Different cache revisions remain distinct, and the shared mirror records which local revision it currently points to. Previous bundles stay available for rollback. Review the changes before committing, especially if you edited a skill to contain private information.

See the [sync guide](docs/sync.md) for the source policy and safeguards. No recurring task or background sync is configured.

## How I work with these skills

The [project workflow](docs/workflow.md) is a human-facing account of how I approach projects. It was rebuilt from my direct requests in the local Codex session files. It covers project discovery, Wayfinder and Grill with Docs, specs and tickets, Burn and Improve AIO, frontend iteration, research and bookmarks, meaningful verification, delegation, handoffs, writing, teaching, and coursework.

It also explains how my preferences changed, including frontend tool routing and branches versus local main work. The [evidence notes](docs/workflow-evidence.md) describe the history review without publishing chats or raw memories.

## Where the skills came from

These are sources confirmed by the local shared skill lockfile, recorded Git upstreams, or installed plugin metadata. The examples help identify each collection; the [source guide](docs/sources.md) lists the recorded skill names and explains uncertain origins. The [catalog](docs/catalog.md) links each installed copy and version.

### Standalone and shared collections

| Source | Skills or collection |
| --- | --- |
| [Matt Pocock's skills](https://github.com/mattpocock/skills) | Wayfinder, Grill with Docs, To Spec, To Tickets, Implement, Handoff, Code Review, TDD, writing skills, and related project methods. |
| [Emil Kowalski's skills](https://github.com/emilkowalski/skills) | Emil Design Engineering, Apple Design, animation skills, Pick UI Library, and native design methods. |
| [Jakub Krehel's skills](https://github.com/jakubkrehel/skills) | Better Interface, Better UI, Interface Review, accessibility, layout, typography, colors, and writing. |
| [Make Interfaces Feel Better](https://github.com/jakubkrehel/make-interfaces-feel-better) | The skill of the same name. |
| [OKLCH skill](https://github.com/jakubkrehel/oklch-skill) | Color work with OKLCH. |
| [Taste](https://github.com/Leonxlnx/taste-skill) | Design Taste Frontend, Brandkit, redesign, image-to-code, and other visual design skills. |
| [Kit Langton's skills](https://github.com/kitlangton/skills) | Effect. |
| [shadcn Improve](https://github.com/shadcn/improve) | Improve. |
| [Biome Anti-Slop](https://github.com/norbertbodziony/biome-anti-slop) | Biome Anti-Slop. |
| [Anti-Slop](https://github.com/dmmulroy/anti-slop) | Install Anti-Slop. |
| [Next.js](https://github.com/vercel/next.js) | Next Partial Prefetching Adoption, as recorded by the installed shared lockfile. |
| [Antoine van der Lee's SwiftUI skill](https://github.com/avdlee/swiftui-agent-skill) | SwiftUI Expert Skill. |
| [Paul Hudson's SwiftUI skill](https://github.com/twostraws/swiftui-agent-skill) | SwiftUI Pro. |
| [Transitions.dev](https://github.com/Jakubantalik/transitions.dev) | Transitions Dev and Transitions Polish. |

### Plugin and marketplace collections

| Source | Installed collection |
| --- | --- |
| [gstack](https://github.com/garrytan/gstack) | Product ideation, planning, reviews, browser work, and related skills. |
| [Superpowers](https://github.com/obra/superpowers) | Debugging, testing, planning, code review, and agent workflows. |
| [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin) | Compound Engineering plugin skills. |
| [Cursor plugins / pstack](https://github.com/cursor/plugins/tree/main/pstack) | Pstack's installed copy, including Unslop, Bro, and its project methods. |
| [Anthropic official plugins](https://github.com/anthropics/claude-plugins-official) | Locally available official marketplace packages inspected during sync. Packages without a `SKILL.md` do not add skill entries. |
| [Vercel plugin](https://github.com/vercel/vercel-plugin) | Next.js, React, deployment, and related Vercel skills. |
| [Cloudflare skills](https://github.com/cloudflare/skills) | Cloudflare development and platform skills. |
| [Convex agent plugins](https://github.com/get-convex/convex-agent-plugins) | Convex skills. |
| [Notion Cursor plugin](https://github.com/makenotion/cursor-notion-plugin) | Notion plugin skills. |
| [Context Cursor plugin](https://github.com/context-dot-dev/cursor-plugin) | Context plugin skills. |
| [Figma MCP server guide](https://github.com/figma/mcp-server-guide) | Figma integration skills. |
| [Fullstory Subtext](https://github.com/fullstorydev/subtext) | Subtext plugin skills. |
| [Resend skills](https://github.com/resend/resend-skills) | Email-related Resend skills. |
| [Sanity agent toolkit](https://github.com/sanity-io/agent-toolkit) | Sanity skills. |
| [Prisma Cursor plugin](https://github.com/prisma/cursor-plugin) | Prisma skills. |
| [shadcn/ui](https://github.com/shadcn-ui/ui) | The shadcn plugin skill. |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Ponytail agent workflow skills. |

Other packages came from the installed Codex OpenAI marketplaces or the apps' own built-ins. Their local package sources are recorded even when no upstream repository was available. I commissioned or customized workflows such as Burn, Improve AIO, Frontend AIO, and the universal study templates. Some standalone copies, including Motion and the local Unslop variant, do not have a confirmed installation origin; they remain marked as uncertain. A similarly named marketplace skill is not proof that those copies are identical.

These links identify recorded sources, not a promise that today's upstream copy matches the archived version. Third-party license notices stay with the bundles; see [RIGHTS.md](RIGHTS.md).

## Scope and rights

This export excludes credentials, auth state, personal chats, raw memories, global assistant instructions, unrelated project links, plugin hook registrations, and generated runtime files. The [snapshot report](docs/snapshot.md) gives counts and the verification results. File-level exclusions are in the inventory report.

Third-party notices stay with their packages. Some installed copies have no license notice. This archive does not grant rights to redistribute them, and no license applies to the collection as a whole. Read [RIGHTS.md](RIGHTS.md) before sharing anything outside this private repository.
