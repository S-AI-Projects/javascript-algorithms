import runPalindromeExample from '../example';

describe('isPalindrome worked example', () => {
  it('executes and asserts the complete input-to-result trace', () => {
    const output = runPalindromeExample();

    expect(output).toEqual([
      'Input: "abba"',
      'Normalization: none (exact character comparison)',
      'Step 1: [0] "a" === [3] "a" -> match',
      'Step 2: [1] "b" === [2] "b" -> match',
      'Stop: left=2, right=1; left < right is false',
      'Result: true',
    ]);
  });
});
