# Local logic and asynchronous state

Trace the state holder's creation and initial work. Ensure fixtures and dispatcher overrides precede the trigger. Inspect which scheduler owns each operation, whether virtual time reaches delays, and whether tasks escape the test scope. Check cleanup of collectors, global dispatchers and shared fakes after failures.

For a stream verify collection starts when required, replay or conflation matches the claim and assertions observe the relevant emissions. A final settled value may miss a required loading transition. Hold a controlled result to observe intermediate state. Check cancellation, late completion and exceptions after the trigger.

Use independent expected values. Check that mocked returns cannot bypass the actual reducer. A captured event call can establish dispatch but cannot establish reception by a recreated observer. Keep setup local so one reducer error does not break unrelated unit cases.
