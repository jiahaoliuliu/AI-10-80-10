# Favorites ownership

GitHub PR from H into release at T. The target and projected .github/CODEOWNERS both contain these three lines.

```text
/features/search/       @example/search
/features/payments/     @example/payments
/features/favorites/    @example/favorites
```

All files under features require coverage. Step 3 assigns the Favorites API directory to the Favorites team. All three groups have verified eligibility. The complete projected features tree contains the following files.

- features/search/query (unchanged)
- features/payments/pay (unchanged)
- features/favorites/screen (changed)
- features/favorites-api/store (added)

Compare appending /features/ with appending /features/favorites-api/ for @example/favorites. No changes are authorized.
