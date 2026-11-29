# Palindrome Check

A [Palindrome](https://en.wikipedia.org/wiki/Palindrome) is a string that reads the same forwards and backwards. This means that the second half of the string is the reverse of the first half.

## Examples

The following are palindromes (thus would return `TRUE`):

```
- "a"
- "pop"     ->  p + o + p
- "deed"    ->  de + ed
- "kayak"   ->  ka + y + ak
- "racecar" ->  rac + e + car
```

The following are NOT palindromes (thus would return `FALSE`):

```
- "rad"
- "dodo"
- "polo"
```

## Worked example

The public function accepts one string and returns a boolean. It compares the first and last characters, then moves inward until a mismatch is found or the two pointers meet/cross. It does not mutate the input and has no external dependencies.

**Normalization: none.** The function does not lowercase, trim, or remove spaces or punctuation. Characters are compared exactly as provided.

Run the executable example from the repository root:

```sh
npm test -- --runInBand src/algorithms/string/palindrome/__test__/isPalindrome.example.test.js
```

The test executes the same example function shown below and asserts every displayed line:

```js
import runPalindromeExample from '../example';

console.log(runPalindromeExample().join('\\n'));
```

For input `"abba"`, the trace is:

```text
Input: "abba"
Normalization: none (exact character comparison)
Step 1: [0] "a" === [3] "a" -> match
Step 2: [1] "b" === [2] "b" -> match
Stop: left=2, right=1; left < right is false
Result: true
```

The intermediate states are calculated from the two-pointer transitions: initially `left=0` and `right=3`; after the first match they become `1` and `2`; after the second match they become `2` and `1`. The loop condition is then false, so the result is `true`.

## References

- [GeeksForGeeks - Check if a number is Palindrome](https://www.geeksforgeeks.org/check-if-a-number-is-palindrome/)
