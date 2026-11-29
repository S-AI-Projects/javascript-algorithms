import isPalindrome from '../isPalindrome';

describe('isPalindrome', () => {
  it.each([
    ['', true],
    ['a', true],
    ['aba', true],
    ['ab', false],
    ['abba', true],
  ])('returns %s -> %s', (input, expected) => {
    const actual = isPalindrome(input);
    process.stdout.write(`PALINDROME_FIXTURE ${JSON.stringify({ input, expected, actual })}\\n`);
    expect(actual).toBe(expected);
  });
});
