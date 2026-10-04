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

To have an agent set up the full collection, give it [AGENT_SETUP.md](AGENT_SETUP.md). It covers all entries, version choices, dependencies, and checks in each app.

Use `--tool cursor` or `--tool claude` for those apps. Repeat `--id` to select several skills. The installer keeps the package structure and links the chosen skill into the app's discovery directory. It refuses to replace an existing skill that it does not own or to install conflicting versions under the same name.

Read the [installation guide](docs/installation.md) for discovery paths, plugin dependencies, built-ins, Mac-specific paths, and rollback. Many marketplace skills need their original plugin or a connected service. Copying their instructions does not install those tools.

## Refresh from installed local copies

Update or edit skills in the usual apps first. Then run this manually on the computer whose installed copies you want to archive.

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

The [coding workflow](docs/workflow.md) describes the conventions supported by local evidence, including Frontend AIO for frontend work, verification of the rendered result, and explicit invocation of larger orchestrators. It separates those conventions from suggested ways to combine the installed skills.

## Scope and rights

This export excludes credentials, auth state, personal chats, raw memories, global assistant instructions, unrelated project links, plugin hook registrations, and generated runtime files. The [snapshot report](docs/snapshot.md) gives counts and the verification results. File-level exclusions are in the inventory report.

Third-party notices stay with their packages. Some installed copies have no license notice. This archive does not grant rights to redistribute them, and no license applies to the collection as a whole. Read [RIGHTS.md](RIGHTS.md) before sharing anything outside this private repository.
