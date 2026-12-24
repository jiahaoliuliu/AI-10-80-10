---
name: onboard-me
description: "Guide a developer through an unfamiliar repository or a specific module, feature, or execution path. Use when someone asks for onboarding, an architecture overview, a walkthrough of how something works, or where to start reading and testing code."
---

# Onboard me

Write for a developer who knows the language but is new to this codebase. Help them locate the code that matters, explain how it works, and show how to check their understanding.

## Choose the scope

Use the request to select one of two modes.

- **General onboarding** covers the purpose of the system, its major components, how they interact, and how to run a representative test.
- **Focused onboarding** follows a module, user journey, or technical concern. Spend roughly 80% of the explanation on the target and 20% on the surrounding code needed to understand it.

If the scope is unclear, ask whether the reader wants a repository overview or a focused walkthrough. Offer two or three concrete starting points from the repository. If an approximate name has one clear match, state the assumption and continue. If several matches would lead to different explanations, ask which one they mean.

## Investigate the repository

1. **Find the starting point.** Read the relevant README, contributor instructions, build configuration, and architecture decisions. Identify what starts the application, service, job, or library call. In a monorepo, establish which workspace owns the target.
2. **Map the boundaries.** Follow imports, manifests, and registrations to distinguish public interfaces from implementations. Identify shared types and show where a concrete dependency is selected. Explain any documented restrictions on dependencies.
3. **Trace one real example.** Start with a visible action, request, or event. Follow the actual calls to the business rule, data source, and observable result. Identify where state changes, which work runs asynchronously, and what happens on failure. Include cache, network, or persistence boundaries only when they participate in the trace.
4. **Check the explanation.** Find a test that exercises the example. Compare its assertions with the behavior described in the documentation. If they disagree, cite both and identify what remains uncertain.
5. **Find a practical first check.** Locate setup prerequisites, the relevant build target, and a focused test command in project scripts, CI, or contributor documentation. Include the working directory and any required configuration names. Omit secret values. Distinguish commands you ran successfully from commands you only found in the repository.

For an Android screen, for example, follow the navigation entry, UI event, state holder, data access, and state observed by the UI. Check how lifecycle changes affect active work. For a service, follow a request from route registration through validation and storage to its response. Use the actual stack and skip layers that do not exist.

## Write the walkthrough

Return a concise Markdown guide titled for the selected scope. Use 6–10 short bullets or sections for a general overview and 5–8 for a focused walkthrough. Include the following where relevant.

- **Purpose.** Explain what someone can accomplish with this system or feature.
- **Where to start.** Name the first two or three files to open, the relevant symbols, and what to look for in each. Use repository-relative paths.
- **How it works.** Show the example as a short sequence of actual symbols joined by arrows. Explain one important decision or failure path along the way.
- **How to verify it.** Give the smallest useful test or local run command, what the reader should observe, and any missing prerequisites.
- **What to watch for.** Flag important constraints, conflicts between sources, and gaps in the investigation. Separate observed facts from inferences.
- **Possible follow-ups.** Offer three to five specific paths for deeper exploration based on what you found.

Keep the first response short. For a deeper request, expand the relevant section with a dependency diagram, detailed trace, or test walkthrough. When asked for a standalone document, include a brief AI-generated review notice and use the repository's documentation conventions. Avoid exposing personal paths, credentials, or private account details in examples.
