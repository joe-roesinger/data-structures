# data-structures

Joe's interview practice: core data structures written from scratch in
Python 3.12+. The schedule is in
`~/projects/job-hunt-2026/interview-practice/plan.md`.

## Rules

- Joe writes all the code in `src/ds/` himself, starting from a blank file:
  classes, method signatures and implementations. Claude writes specs, tests,
  hints and reviews only, never stubs or class skeletons.
- Each test file starts with a short spec as its docstring: class and method
  names, what they return or raise, and target complexities. No type hints.
  If Joe prefers his own names or error behavior, update the spec and tests
  to match.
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
- `tests/`: pytest, one file per structure, with its spec at the top
- `README.md`: each structure with its operation costs, added once it's done

Run tests with `.venv/bin/pytest`.
