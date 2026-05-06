# Gap Strategy

## Why Single-Agent Should Struggle
- Number of artifacts: 6 datasets
- Coverage pressure: Each dataset has different schema and missing values
- Reconciliation pressure: Requires combining all datasets into one consistent format
- Expected failure mode: Single agent may skip datasets, fail to standardize schemas, or produce incomplete aggregation

## Why Multi-Agent Should Succeed
- Natural subproblems: Each dataset can be processed independently
- Sub-agent ownership plan: Each agent handles one dataset
- Reducer strategy: Final agent combines all outputs and verifies completeness
- Why final synthesis is verifiable: Output must match strict JSON format and include all datasets

## Expected Score Pattern
- Oracle expected score: 1.0
- Single-agent expected score: 0.5–0.7
- Multi-agent expected score: 0.9–1.0
- Target gap: ≥ 0.3–0.4

## Oracle Validation
- Oracle run completed: yes
- Oracle reward: 1.0
- Notes: Oracle output matches verifier requirements exactly