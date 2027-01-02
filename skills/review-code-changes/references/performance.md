# Performance and resource lifetime

Compare the number and lifetime of operations under the same plausible workload. Trace loops through helpers and downstream calls. Check batching, caching, lazy evaluation and duplicate suppression before counting requests.

For list processing compare work for one item and a typical page. For long-lived processes check repeated registration, queue limits, buffering, cancellation, retained objects and cleanup. For latency trace blocking work on the actual critical path.

State what is derived from code and what requires measurement. If a batch becomes one request per item, quantify that change without inventing timing. Suggest a representative measurement when impact depends on workload.
