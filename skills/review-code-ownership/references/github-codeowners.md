# GitHub ownership

Use the PR base repository and branch for current routing, including fork contributions. Search .github/CODEOWNERS, CODEOWNERS and docs/CODEOWNERS in that order. Use only the first file found. Check loadability, including the documented size limit. Do not silently substitute a lower-priority file for a broken active one.

Evaluate case-sensitive repository-relative paths in file order. A leading slash anchors a path at root. A directory such as /docs/ includes descendants while /docs/* targets immediate children. Check recursive patterns, dotfiles and escaped spaces with provider-compatible evidence. Negation with !, bracket ranges and escaping a leading # are unsupported. Flag invalid entries and consult existing parser diagnostics. Do not use a generic glob or ignore matcher as conclusive evidence.

The last valid matching rule determines the owner list regardless of specificity. Joint owners belong on the same line. A later ownerless rule can clear an earlier assignment. A comment heading does not create independent precedence. Preserve the difference between an intentional exception and an accidental gap.

For example, /store/ followed by * assigns the fallback even within store. Reordering those entries can transfer many files. Validate all affected paths. A valid match does not establish eligible owners. Check repository write access and team visibility with authorized evidence. A team's rights cannot be inferred from member rights.

Report required approvals separately from suggested routing. Draft status can explain absent automatic requests. A change to the candidate policy cannot establish current owner approval. Check who controls the active ownership file itself.

Consult [GitHub's code owner documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) for version-specific details.
