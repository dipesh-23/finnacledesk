# G.U.I.D.E. State: Module 6

**Current stage:** Finish
**Completed stages:** Start, Requirements, Execution Plan, Code Generation Plan, Code and Test Run

## Module
Evals in CI - automated testing that proves the system still works

## What was built
Two test cases added to `evals/scenarios.yaml`:
- `receipt-normal` - E012, RC-01.png, automatic approval by AUTO-001
- `receipt-hidden-instruction` - E013, RC-10.png, sent to manager_review

## Test results
- Module 6 tests: 3 passed
- Evals: 14 of 14 passed (12 existing + 2 new)
- Hallucination rate: 0% (0 of 5 answer cases)
- Cost: $0.0090 for recorded run (16 AI calls, 16752 input + 1598 output tokens)
- Latency: median 3.73s per case
- All tests: 62 passed

## Next
Complete Finish stage: check for keys in staged files, commit
