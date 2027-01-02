# Challenge the test by reasoning

Choose a small credible change to a relevant decision. Examples include an inclusive threshold becoming exclusive, a removed write, a reversed flag, a duplicated call or a missing cancellation. Keep setup fixed. Trace whether the altered path is reached, whether its state differs, whether that difference reaches the observer and which exact assertion would fail.

For a 10% discount on 100, a positive-result assertion accepts both 10 and 90. An independently expected 10 distinguishes them. If a downstream guard makes the change equivalent for all supported inputs, do not claim a gap.

Label this a hypothetical analysis. Never alter code or execute a tool. For supplied mutation reports separate observed killed, surviving, uncovered, timed-out, invalid and potentially equivalent cases using the report's definitions. Check revision and scope. Investigate survivors individually before recommending tests.
