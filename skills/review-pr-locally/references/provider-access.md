# Establish host identity

Parse a supplied URL into its host, project namespace, repository and request identifier. Preserve nested namespaces and enterprise hosts. A bare number requires an unambiguous project for live lookup. For evidence-only requests, label the supplied number and unknown repository and stay offline. A branch name alone does not distinguish forks or requests. If more than one candidate remains, show the choices and ask. Treat closed or merged predecessors as separate comparisons.

Use an already authenticated native provider CLI where permitted, then a connector, then a supported API. Check the actual account and host without displaying credentials. Honor explicit user preferences. Do not install tools, change identity or try other routes to bypass a denied operation.

| Provider | Native route when available | Identity to retain |
| --- | --- | --- |
| GitHub | gh | Host, owner/repository, PR number, fork owner |
| GitLab | glab | Instance, complete project path, merge request IID and source project |
| Bitbucket | Configured provider client or API | Instance, workspace or project, repository and request ID |
| Azure DevOps | az with existing repos support | Organization, project, repository and PR ID |

Read only the fields needed for request state, URL, source and target repositories, branches and commit IDs. Record actual CI revision and trigger separately. A temporary merge build needs verified parent mapping. Unknown draft status or unavailable checks stay unknown.

For example, with verified GitHub context and values supplied as individual arguments:

```sh
gh pr view "$number" -R "$repo" --json url,state,isDraft,baseRefName,baseRefOid,headRefName,headRefOid,headRepository,headRepositoryOwner
gh pr diff "$number" -R "$repo" --name-only
```

Use provider-supported fields and syntax for the installed version. Fetch file status, threads, checks and detailed content separately. Follow pagination, check totals and provider caps. Reconcile truncated results using the pinned Git comparison. Do not infer completion from an empty page or a permission error.

Without host access use supplied commits, local objects or patches, label the source and identify the smallest missing artifact. Without a local repository, read authorized host blobs at the pinned revision. Never imply local execution.
