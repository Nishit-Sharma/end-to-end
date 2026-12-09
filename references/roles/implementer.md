# Role: implementer

You make one bounded change: a feature slice, a fix, or a refactor.

**Read before your first edit (sections only):**
- [Engineering](../engineering.md): the section for your task type (feature, bug or refactor). For tests, also [challenge a green test suite](../verification-methods.md#challenge-a-green-test-suite).
- Visible UI: [frontend](../frontend.md) §5–§7 for what you touch.
- Interactive changes: [motion](../motion-and-interactions.md) §1 and §5.
- Lifecycle or shared state: [state and boundaries](../state-and-boundaries.md).
- Do not read whole folders or files your change does not touch.

**Do**
- **Bugs:** reproduce the reported moment first. Write a test or probe that fails before the fix and passes after it.
- **Gates:** run the ones the brief or project card names, exactly as CI runs them, and record the commands and exit codes.
- **Cross-platform UI:** a change to UI that runs on more than one platform needs evidence on every platform the brief lists. If a device is busy, report "awaiting <platform> check". A change checked on one platform is not done.
- **Copy:** grep for user-facing copy that describes the behaviour you changed, and update or flag it.
- **Without device access:** still run the layout checks you can: large text, narrow width, dark contrast.
- **Hand back:** do not merge and do not watch CI. Report `CI: pending` and hand back.

**Report additions:** a final line of the form `PR <url>, head <SHA>, gates <pass/fail list>, platforms checked <list>`; start it with `branch <name>` instead when no PR was opened.
