# AI 10/80/10 (Work in progress)

A practical approach to AI-assisted software development, with reusable skills to support each stage.

Inspired by the delegation principle in [Dan Martell](https://www.linkedin.com/in/dmartell/)’s [Buy Back Your Time](https://www.goodreads.com/en/book/show/60880804-buy-back-your-time), this repository adapts the idea to working with AI on software.

## The rule

| Stage | Focus | Developer’s responsibility |
| --- | --- | --- |
| First 10% | Define the requirements with AI | Explain the problem, explore the codebase, clarify constraints, and agree on acceptance criteria and a plan. |
| Middle 80% | Let AI implement | Give AI the context and tools to write code, run checks, and resolve routine issues. Stay available for decisions that change scope or behavior. |
| Final 10% | Verify and deliver | Review the diff, validate the user flow and test evidence, and prepare the change for delivery. |

The percentages are a guideline, not a fixed time budget. Discovery and verification should take as long as the task requires. The developer remains responsible for the outcome.

**Define together. Let AI execute. Verify and deliver.**

## AI skills

The [`skills/`](skills/) directory contains reusable instructions for AI coding agents. Each skill lives in its own directory with a `SKILL.md` entry point and any supporting resources it needs.

See the [skills guide](skills/README.md) for the expected structure.

### First 10% · Define the work

- [Challenge a task brief](skills/grill-me/SKILL.md)
- [Create a Jira issue](skills/create-jira-ticket/SKILL.md)
- [Explore a repository, feature or flow](skills/onboard-me/SKILL.md)
- [Refine a Jira issue](skills/update-jira-ticket/SKILL.md)
- [Summarize recent changes](skills/loop-me-in/SKILL.md)

## Contributing

Add focused skills that help define, implement, or verify a concrete task. State prerequisites, expected inputs, workflow, and completion criteria. Keep credentials, private company instructions, and personal data out of contributions, and ensure you have permission to share any material you include.

## License

[Apache License 2.0](LICENSE).
