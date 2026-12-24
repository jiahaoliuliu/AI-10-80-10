# Example output

## First reply

Which time period would you like to review?

1. Since my last commit
2. Past X days
3. Past week
4. Past month
5. Custom date range

## After choice 5

What start and end dates should I use? Enter YYYY-MM-DD or use “now” for the end.

## After both dates

🧩 Search demo · local snapshot of `origin/main`

🕒 May 4–7, 2026 inclusive, UTC

📊 4 commits reviewed, 2 retained

**Summary.** Refresh now clears filters before fetching results. Search tests also run in CI, but the history alone does not establish whether they cover Back navigation.

**Key changes**

- `17aa002` · Casey · Clear filters before loading in `SearchModel.refresh`. Check this first when investigating lost selections.
- `17aa005` · Lucia · Add search tests to CI in `ci.yml`.

**Notes.** Excluded one automated dependency bump and one formatting change. The experimental fix is outside this branch. Pull requests were not checked.
