import { generateKeyMatrix, hillCipherEncrypt, hillCipherDecrypt } from '../hillCipher';

describe('hillCipher', () => {
  it('should throw an exception when trying to decipher', () => {
    expect(hillCipherDecrypt).toThrow('This method is not implemented yet');
  });

  it('should throw an error when message or keyString contains none letter character', () => {
    const invalidCharacterInMessage = () => {
      hillCipherEncrypt('hell3', 'helloworld');
    };
    const invalidCharacterInKeyString = () => {
      hillCipherEncrypt('hello', 'hel12world');
    };
    expect(invalidCharacterInMessage).toThrow(
      'The message and key string can only contain letters',
    );
    expect(invalidCharacterInKeyString).toThrow(
      'The message and key string can only contain letters',
    );
  });

  it('should throw an error when the length of the keyString has a square root which is not integer', () => {
    const invalidLengthOfKeyString = () => {
      hillCipherEncrypt('ab', 'ab');
    };
    expect(invalidLengthOfKeyString).toThrow(
      'Invalid key string length. The square root of the key string must be an integer',
    );
  });

  it('should throw an error when the length of the keyString does not equal to the power of length of the message', () => {
    const invalidLengthOfKeyString = () => {
      hillCipherEncrypt('ab', 'aaabbbccc');
    };
    expect(invalidLengthOfKeyString).toThrow(
      'Invalid key string length. The key length must be a square of message length',
    );
  });

  it('maps each key character to the expected matrix cell', () => {
    expect(generateKeyMatrix('ABCD')).toEqual([
      [0, 1],
      [2, 3],
    ]);
  });

  it('generates a correctly dimensioned 1x1 key matrix', () => {
    const keyMatrix = generateKeyMatrix('C');

    expect(keyMatrix).toHaveLength(1);
    expect(keyMatrix[0]).toHaveLength(1);
    expect(keyMatrix).toEqual([[2]]);
  });

  it('preserves zero-valued cells in a key matrix', () => {
    const keyMatrix = generateKeyMatrix('AABC');

    expect(keyMatrix).toHaveLength(2);
    expect(keyMatrix[0]).toHaveLength(2);
    expect(keyMatrix).toEqual([
      [0, 0],
      [1, 2],
    ]);
  });

  it('rejects a key whose length cannot form a square matrix', () => {
    expect(() => generateKeyMatrix('ABC')).toThrow(
      'Invalid key string length. The square root of the key string must be an integer',
    );
  });

  it('should encrypt passed message using Hill Cipher', () => {
    expect(hillCipherEncrypt('ACT', 'GYBNQKURP')).toBe('POH');
    expect(hillCipherEncrypt('CAT', 'GYBNQKURP')).toBe('FIN');
    expect(hillCipherEncrypt('GFG', 'HILLMAGIC')).toBe('SWK');
  });
});
