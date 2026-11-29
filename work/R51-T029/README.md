# R51-T029 — Measuring `isSafe`

## Behavior and preconditions

`isSafe(adjacencyMatrix, verticesIndices, cycle, vertexCandidate)` returns a boolean. It reads the last vertex from the non-empty `cycle` (source line 11), looks up the last and candidate vertices in `verticesIndices` (lines 14–15), checks the corresponding matrix cell (line 18), and searches the current path for the candidate key (line 23). It does not mutate the matrix, index object, cycle, or vertices.

The production caller supplies a non-empty partial path and a candidate from the graph's vertex list in `hamiltonianCycleRecursive`. The fixtures use literal matrices, index maps, paths, and independently calculated expected results:
- Smallest valid case: path `[A]`, candidate `B`, and finite edge `A -> B`; expected `true`.
- Ordinary case: path `[A, B, C]`, candidate `D`, and finite edge `C -> D`; expected `true`.

The source-line references are in the regression test comments. The helper is a named export solely so the normal tests and isolated experiment can exercise the exact helper directly; the default `hamiltonianCycle` export is unchanged.

## Complexity

Let `k` be the number of vertices in the current partial path (`cycle.length`). Matrix and object-property lookups take constant time; `cycle.find` may inspect all `k` vertices. Therefore `isSafe` is **O(k) worst-case time** and **O(1) auxiliary space**. This is a worst-case code-based bound, not a claim inferred from timing. A candidate found early can make the scan terminate sooner.

## Experiment method

`measure.test.js` uses path lengths 16, 64, and 256, a fixed seed (29029), a new deterministic input for each of five repetitions per size, and 2,000 calls per repetition. Inputs are constructed before timing. Correctness is asserted before and after the timed interval, and every measured case must return `true`. The benchmark records the median and min/max range in nanoseconds per call. It does not impose a wall-clock pass/fail threshold.

The experiment times only calls to `isSafe`; process startup, dependency installation, input construction, and correctness assertions are outside the timed interval. Results are observations from the local runtime, not a complexity proof.

## Run

```bash
python3 work/R51-T029/check.py
```

The runner installs from the lockfile, runs the focused tests and benchmark, then runs the full repository Jest suite in non-watch mode. It records commands, exit codes, reported test counts, runtime versions, benchmark measurements, and outputs in `results.json`. Any failed command or missing benchmark causes a non-zero exit.
