# R51-T028 — DFS callback fallback behavior

## Public behavior

`depthFirstSearch(graph, startVertex, callbacks?)` traverses from the supplied start vertex and reports visits through callbacks. It returns no traversal result. When callback properties are omitted, `initCallbacks` supplies defaults: `allowTraversal` tracks encountered neighbor keys, while `enterVertex` and `leaveVertex` are no-op functions.

The helper mutates a supplied callbacks object by adding missing callback properties. It does not mutate the graph. There are no external runtime dependencies beyond the repository's graph data structures.

## Fallback branch covered

A directed graph containing A → B → C → A and an isolated D is traversed from A with only `enterVertex` supplied. This reaches the fallback assignments for `allowTraversal` and `leaveVertex`. The test verifies traversal terminates, D is not visited, defaults are installed on the caller's callbacks object, the supplied callback is retained, and the graph remains intact.

The current default guard does not mark the initial vertex before traversal, so A is entered a second time when the cycle returns to it. The test records this existing behavior rather than changing the algorithm. A second traversal with callbacks omitted confirms the public API remains usable. No exception is fabricated: missing optional callbacks are valid input and exercise the documented fallback behavior.

## Checks

Run `python3 work/R51-T028/check.py`. The runner installs dependencies from the lockfile, runs the focused DFS test, then runs the complete Jest suite in non-watch mode. It writes command output, exit codes, tool versions, and the Jest test count to `work/R51-T028/results.json`. A failing command produces a non-zero exit.
