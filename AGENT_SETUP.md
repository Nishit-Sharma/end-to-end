# Install the portable end-to-end workflow

Use this procedure when setting up the default workflow on another computer. Install only `skills/end-to-end`; do not export or install the historical collection.

## Carry out the setup

1. Read `README.md`, `docs/end-to-end.md`, `RIGHTS.md`, and the package's `INSTALL.md` and source notes. Preserve the repository's private visibility. Do not commit, push, or publish as a side effect of setup.
2. Identify the requested assistant and its supported skill directory. Check for an existing end-to-end installation and discovery aliases. Do not read credentials, chat history, memory stores, or unrelated project files.
3. Verify `python3 tools/install_end_to_end.py --verify`. Run the package reference check and the installer tests. These commands need only Python 3 standard library.
4. Preview the selected installation with `python3 tools/install_end_to_end.py --tool codex` or the requested host. Codex and Cursor share one destination. Use `--tool claude` only when Claude needs its own copy. Use `--dest` for another supported parent skill directory.
5. If the user's setup request authorizes the displayed installation, apply that same command with `--apply`. The installer copies only the curated package. An identical existing directory is unchanged; a differing directory or symlink is preserved and blocks replacement. Review a conflict before proposing a separate backup/replacement. Never delete another skill to make setup pass.
6. Rerun the preview. It should report `unchanged`. Run the portability check on the installed directory. Open a fresh session in the destination assistant and check discovery with a harmless task. If the host is unavailable, report filesystem verification separately from untested host behavior.
7. Report changed paths, package file count, checks, and unresolved dependencies or discovery issues. Actual task tools and service sign-ins remain host capabilities; copying the workflow does not install them or grant authority.

## Scope

Do not run `tools/skills.py export`, `tools/share_skills.py`, marketplace updates, hook registration, schedules, credential transfer, or broad local scanning for this setup. Those are independent archive-maintenance actions. The optional full-collection procedure is preserved in [ARCHIVE_AGENT_SETUP.md](ARCHIVE_AGENT_SETUP.md) and requires a request for that broader scope.

The workflow can also be used without installation: provide the whole package folder to an assistant that can read local files, ask it to read `SKILL.md`, and keep its relative resources available.
