export default function runPalindromeExample() {
  const input = 'abba';
  let left = 0;
  let right = input.length - 1;
  let step = 1;
  const lines = [
    `Input: ${JSON.stringify(input)}`,
    'Normalization: none (exact character comparison)',
  ];

  while (left < right) {
    const leftCharacter = input[left];
    const rightCharacter = input[right];
    const matches = leftCharacter === rightCharacter;

    lines.push(
      `Step ${step}: [${left}] ${JSON.stringify(leftCharacter)} === [${right}] ${JSON.stringify(rightCharacter)} -> ${matches ? 'match' : 'mismatch'}`,
    );

    if (!matches) {
      break;
    }

    left += 1;
    right -= 1;
    step += 1;
  }

  const result = isPalindrome(input);
  lines.push(`Stop: left=${left}, right=${right}; left < right is ${left < right}`);
  lines.push(`Result: ${result}`);

  return lines;
}

import isPalindrome from './isPalindrome';
