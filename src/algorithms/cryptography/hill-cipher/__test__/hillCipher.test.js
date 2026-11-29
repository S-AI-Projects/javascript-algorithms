import { hillCipherEncrypt } from '../hillCipher';

describe('hillCipherEncrypt key matrix generation', () => {
  it('maps key characters to matrix cells in row-major order', () => {
    // B, C, D, E map to [[1, 2], [3, 4]].
    // Multiplying by the vector for AB ([0, 1]) yields [2, 4] => CE.
    expect(hillCipherEncrypt('AB', 'BCDE')).toBe('CE');
  });

  it('generates a 1x1 key matrix correctly', () => {
    // D maps to 3 and C maps to 2: (3 * 2) mod 26 = 6 => G.
    expect(hillCipherEncrypt('C', 'D')).toBe('G');
  });

  it('preserves zero-valued cells in a key matrix', () => {
    // A, B, C, A map to [[0, 1], [2, 0]].
    // Multiplying by the vector for AB ([0, 1]) yields [1, 0] => BA.
    expect(hillCipherEncrypt('AB', 'ABCA')).toBe('BA');
  });

  it('rejects a non-square key instead of treating it as a rectangular matrix', () => {
    expect(() => hillCipherEncrypt('AB', 'BC')).toThrow(
      'Invalid key string length. The square root of the key string must be an integer',
    );
  });
});
