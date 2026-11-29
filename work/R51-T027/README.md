# R51-T027 evidence

Task: publish and test a runnable worked example for `isPalindrome`.

## Source inspection

- Public input: one JavaScript string.
- Return value: boolean.
- Mutation: none; the function only reads the string and advances local pointer variables.
- External dependencies: none.
- Normalization: none. It does not lowercase, trim, or remove whitespace/punctuation; comparison is exact and case-sensitive.
- Decisive transition: for `"abba"`, compare indices `0` and `3`, advance to `1` and `2`, compare again, then advance to `2` and `1`. Since `left < right` is false, the function returns `true`.

## Required fixture set

| Input | Expected | Actual (captured by check.py) |
|---|---:|---:|
| `""` | `true` | written to `results.json` |
| `"a"` | `true` | written to `results.json` |
| `"aba"` | `true` | written to `results.json` |
| `"ab"` | `false` | written to `results.json` |
| `"abba"` | `true` | written to `results.json` |

## Reproduction

From the repository root, run:

```sh
python3 work/R51-T027/check.py
```

The runner installs exactly from `package-lock.json` using `npm ci`, runs the focused palindrome tests, then runs the full repository test script in non-watch mode using `npm test -- --runInBand`. It records commands, tool versions, captured outputs, exit codes, the observed nonzero full-suite test count, and actual fixture values in `results.json`. It exits nonzero if installation, focused checks, or the full suite fails.

The GitHub-connected editing environment cannot execute this repository's npm scripts, so no test-run result is claimed here. Run the command above in the checked-out branch to generate the machine-captured evidence file before treating the checks as complete.
