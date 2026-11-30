# data-structures

Joe's interview practice: core data structures written from scratch in
Python 3.12+. The schedule is in
`~/projects/job-hunt-2026/interview-practice/plan.md`.

## Rules

- Joe writes every implementation himself. Claude writes stubs, tests, hints
  and reviews only, never an implementation.
- Hints come only on request, at the level asked for:
  - **L1:** the concept
  - **L2:** the key insight
  - **L3:** the invariant or pointer setup
  - **L4:** pseudocode for the tricky part
- "review" means a senior-interviewer review: correctness, stated vs. actual
  complexity, naming, edge cases, and more Pythonic options.
- Never commit or push unless Joe asks.

## Layout

- `src/ds/`: one module per structure
- `tests/`: pytest, one file per structure
- `README.md`: each structure with its operation costs, added once it's done

Run tests with `.venv/bin/pytest`.
