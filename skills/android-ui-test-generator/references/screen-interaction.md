# Screen interaction

- Identify the owner of the control. Use Espresso for Views, Compose semantics for composables and the project's system interaction tooling for permission dialogs or other OS surfaces. In mixed screens, move between tools at the ownership boundary.
- Prefer meaningful semantics, roles, resource IDs or stable test tags. Use exact visible text when copy is the contract and the fixture controls the locale. Check the matching element is unique. Avoid screen coordinates and index-based guesses.
- Install external responses before the request. When launch triggers loading, arrange the server first and launch explicitly. Avoid auto-launch rules that consume fixtures before setup.
- A missing element is ambiguous while the screen is loading. Await a positive marker specific to the resolved account or content. Distinguish a hidden view from a view absent from the hierarchy. Require a failing check for each expected result.
- For loading, hold the response before triggering work. Assert visible progress and release the response even if the assertion fails. Keep idling signals free of business data. Avoid waiting on a resource that stays busy for the entire state under test.
- For affected layouts, select representative locales, font scales and themes. Confirm accessibility scans ran against settled content and generated required artifacts. Leave new screenshot baselines for review.
