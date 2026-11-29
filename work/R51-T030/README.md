# R51-T030 — Hill cipher key-matrix regression

## Behavior under test

The private `generateKeyMatrix(keyString)` helper in
`src/algorithms/cryptography/hill-cipher/hillCipher.js` converts a key string
whose length is a perfect square into a square numeric matrix. It consumes one
character per cell in row-major order and maps each character to its code point
modulo the code point for `A`. It does not mutate the input string and relies
on the repository's `Matrix.generate` helper.

The function is private, so the regression tests exercise it through the
existing public `hillCipherEncrypt(message, keyString)` interface. No test-only
export or production-code change is required. Rectangular matrices are not
supported by this string-based interface because the matrix size is derived
from the square root of the key length; the test preserves that rejection.

## Independently calculated fixtures

| Key | Expected matrix | Message vector | Expected ciphertext |
| --- | --- | --- | --- |
| `BCDE` | `[[1, 2], [3, 4]]` | `[0, 1]` (`AB`) | `CE` |
| `D` | `[[3]]` | `[2]` (`C`) | `G` |
| `AABC` | `[[0, 0], [1, 2]]` | `[0, 1]` (`AB`) | `AC` |

For example, `[[1, 2], [3, 4]] × [0, 1] = [2, 4]`, which maps to
`CE`. The zero-containing fixture gives `[[0, 0], [1, 2]] × [0, 1] = [0, 2]`,
which maps to `AC`. A three-character key is rejected with the existing
non-square-length error. The existing encryption and invalid-input tests are
retained.

## Mutation experiment

The protected test is named
**maps key characters to matrix cells in row-major order**. The plausible
one-line mutant changes `keyStringIndex += 1` to `keyStringIndex += 2`,
skipping every other key character. The runner first requires the original
focused suite to pass, then runs that same named test against the temporary
mutant and requires an assertion failure. The source is restored in a
`finally` block; the mutant is never committed.

## Run

From the repository root:

```bash
python3 work/R51-T030/check.py
```

The runner installs dependencies from the lockfile, runs lint, the focused
Hill cipher tests, the targeted mutation check, and the full Jest suite in
non-watch mode. It records commands, exit codes, output, fixture expectations,
and runtime versions in `work/R51-T030/results.json`. Unexpected results exit
non-zero.
