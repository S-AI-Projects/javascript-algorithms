# R51-T030 — Hill cipher key matrix regression

## Behavior under test

The key-matrix builder in `hillCipher.js` is now a named export as an additive test seam; the existing `hillCipherEncrypt` and `hillCipherDecrypt` exports remain unchanged. `generateKeyMatrix(keyString)` accepts a string whose length is a perfect square and returns a square numeric matrix filled row-by-row. Each character is converted using its code point modulo the code point for `A`.

The implementation derives both dimensions from `Math.sqrt(keyString.length)`. Therefore a rectangular key matrix is not supported by this string-based API. The tests deliberately assert rejection of a three-character key rather than applying rectangular-matrix expectations to it.

## Explicit fixtures

| Input | Expected shape | Expected matrix |
| --- | --- | --- |
| `ABCD` | 2 × 2 | `[[0, 1], [2, 3]]` |
| `C` | 1 × 1 | `[[2]]` |
| `AABC` | 2 × 2 | `[[0, 0], [1, 2]]` |
| `ABC` | invalid | Throws the documented non-square-length error |

The expected values are independently calculated from A → 0, B → 1, C → 2, D → 3. No determinant is relevant: this task tests key-matrix construction, not a determinant interface.

## Mutation experiment

The focused test named **maps each key character to the expected matrix cell** protects the row-major character-index progression. The runner temporarily mutates the index increment from `keyStringIndex += 1` to `keyStringIndex += 2`. The original focused test must pass and the same named assertion must fail against that mutant. The runner restores the original source in a `finally` block; the mutant is never committed.

## Run

From the repository root:

```bash
python3 work/R51-T030/check.py
```

The runner installs the lockfile dependencies, runs lint, the focused Hill cipher tests, the deliberate mutation check, and the full Jest suite in non-watch mode. It records command output, exit codes, test/tool versions and results in `results.json`.
