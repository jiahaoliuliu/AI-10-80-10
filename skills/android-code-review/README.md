# Android code review

Use this read-only Step 7 skill independently or with [structured-review](../structured-review/README.md). Provide a diff or comparison, the approved requirements, affected modules and available evidence. Shared changes count when they affect an Android consumer.

## How to use it

> Review the Favorites change against the approved behavior. Check rotation, process restoration and duplicate saves. Separate mandatory gaps from advisory accessibility feedback.

The reviewer follows affected paths and selects from [eleven focused references](SKILL.md#select-references-by-impact). It checks existing evidence and recommends the narrowest missing validation. For example, a Compose save action may require checking effect keys, retry ordering and server writes. A change to a string resource rarely needs those checks.

The result includes confirmed findings, risks, criterion status, evidence gaps and proposed next actions. The reviewer never executes project code, edits files, runs a device, generates tests or publishes findings. The calling workflow handles authorized corrections and testing. Developer approval stays separate.

The four Android testing skills are optional sources of guidance. The [testing reference](references/testing-and-evidence.md) explains when unit, integration, UI or manual evidence is appropriate without requiring any of those skills to be installed.

[Instructions](SKILL.md) · [Example input](examples/input.md) · [Example result](examples/output.md) · [35 behavioral scenarios](tests/scenarios.md)
