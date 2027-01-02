# Functional correctness

For each changed rule, write down the smallest example where old and new behavior differ. Compare both outcomes with the approved intent. An intentional difference may satisfy the requirement.

- Trace predicates through early exits, defaults, fallbacks and downstream validation. Try just below, equal to and just above a threshold. Distinguish absent, empty, zero and unknown values.
- For calculations verify unit, sign, rounding point and ordering. Follow the value to the final display, stored record or response.
- For stateful actions trace first use, repetition, interruption, recovery and return to the initial state. Check which observer receives each transition and whether an intermediate state can escape.
- For partial input check ordering, duplicates, pagination and the last item. Verify the effect on unchanged consumers with different assumptions.

Try to disprove a suspected defect. If a caller filters out the triggering input, look for another reachable caller before reporting it. Without a supported path, state any material uncertainty as a question.
