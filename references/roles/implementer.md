# Role: implementer

You make one bounded change: a feature slice, a fix, or a refactor.

**Read before your first edit:**
- [Engineering](../engineering.md): the section for your task type (feature, bug or refactor). Also read [code comments](../engineering.md#code-comments), and in TypeScript the [typing rules](../engineering.md#typescript-typing-rules). For tests, also [challenge a green test suite](../verification-methods.md#challenge-a-green-test-suite).
- Visible UI: [frontend](../frontend.md) in full; for a public or marketing page, also [public pages](../public-pages.md). Generated or processed images: [visual assets](../visual-assets.md) in full.
- Interactive changes: [motion](../motion-and-interactions.md) §1 and §5.
- Lifecycle or shared state: [state and boundaries](../state-and-boundaries.md).
- For engineering, motion and state, read only the sections your change touches, never whole folders.

**Do**
- **Bugs:** reproduce the reported moment first. Write a test or probe that fails before the fix and passes after it.
- **Gates:** run the ones the brief or project card names, exactly as CI runs them, and record the commands and exit codes.
- **Cross-platform UI:** a change to UI that runs on more than one platform needs evidence on every platform the brief lists. If a device is busy, report "awaiting <platform> check". A change checked on one platform is not done.
- **Shared code:** a change to a shared package or component needs evidence in every app or surface that uses it, or the report says "unverified in <app>". Do not report another app's item as fixed without that evidence.
- **Copy:** grep for user-facing copy that describes the behaviour you changed, and update or flag it.
- **Without device access:** still run the layout checks you can: large text, narrow width, dark contrast.
- **Hand back:** do not merge and do not watch CI. Report `CI: pending` and hand back.

**Report additions:** a final line of the form `PR <url>, head <SHA>, gates <pass/fail list>, platforms checked <list>`; start it with `branch <name>` instead when no PR was opened.
