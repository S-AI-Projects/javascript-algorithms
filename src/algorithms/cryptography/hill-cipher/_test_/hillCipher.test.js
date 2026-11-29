import { hillCipherEncrypt, hillCipherDecrypt } from '../hillCipher';

describe('hillCipher', () => {
  it('should throw an exception when trying to decipher', () => {
    expect(hillCipherDecrypt).toThrow('This method is not implemented yet');
  });

  it('should throw an error when message or keyString contains none letter character', () => {
    expect(() => hillCipherEncrypt('hell3', 'helloworld')).toThrow(
      'The message and key string can only contain letters',
    );
    expect(() => hillCipherEncrypt('hello', 'hel12world')).toThrow(
      'The message and key string can only contain letters',
    );
  });

  it('should throw an error when the length of the keyString has a square root which is not integer', () => {
    expect(() => hillCipherEncrypt('ab', 'ab')).toThrow(
      'Invalid key string length. The square root of the key string must be an integer',
    );
  });

  it('should throw an error when the length of the keyString does not equal to the power of length of the message', () => {
    expect(() => hillCipherEncrypt('ab', 'aaabbbccc')).toThrow(
      'Invalid key string length. The key length must be a square of message length',
    );
  });

  it('maps key characters to matrix cells in row-major order', () => {
    // B, C, D, E map to [[1, 2], [3, 4]]. Multiplying by [0, 1] yields [2, 4] => CE.
    expect(hillCipherEncrypt('AB', 'BCDE')).toBe('CE');
  });

  it('generates a 1x1 key matrix correctly', () => {
    // D maps to 3 and C maps to 2: (3 * 2) mod 26 = 6 => G.
    expect(hillCipherEncrypt('C', 'D')).toBe('G');
  });

  it('preserves zero-valued cells in a key matrix', () => {
    // A, A, B, C map to [[0, 0], [1, 2]]. Multiplying by [0, 1] yields [0, 2] => AC.
    expect(hillCipherEncrypt('AB', 'AABC')).toBe('AC');
  });

  it('rejects a key whose length cannot form a square matrix', () => {
    expect(() => hillCipherEncrypt('AB', 'ABC')).toThrow(
      'Invalid key string length. The square root of the key string must be an integer',
    );
  });

  it('should encrypt passed message using Hill Cipher', () => {
    expect(hillCipherEncrypt('ACT', 'GYBNQKURP')).toBe('POH');
    expect(hillCipherEncrypt('CAT', 'GYBNQKURP')).toBe('FIN');
    expect(hillCipherEncrypt('GFG', 'HILLMAGIC')).toBe('SWK');
  });
});
