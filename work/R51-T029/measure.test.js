import fs from 'fs';
import path from 'path';
import GraphVertex from '../../src/data-structures/graph/GraphVertex';
import { isSafe } from '../../src/algorithms/graph/hamiltonian-cycle/hamiltonianCycle';

const BASE_SEED = 29029;
const SIZES = [16, 64, 256];
const REPETITIONS = 5;
const ITERATIONS = 2000;

function makeInput(pathLength, seed) {
  let state = seed;
  const nextValue = () => {
    state = (state * 1664525 + 1013904223) % 4294967296;
    return state;
  };

  const cycle = Array.from({ length: pathLength }, (_, index) => {
    return new GraphVertex(`V${index}-${nextValue()}`);
  });
  const candidate = new GraphVertex(`candidate-${nextValue()}`);
  const verticesIndices = {};
  cycle.forEach((vertex, index) => {
    verticesIndices[vertex.getKey()] = index;
  });
  verticesIndices[candidate.getKey()] = pathLength;

  const adjacencyMatrix = Array(pathLength + 1).fill(null).map(() => {
    return Array(pathLength + 1).fill(Infinity);
  });
  adjacencyMatrix[pathLength - 1][pathLength] = 1;

  return {
    adjacencyMatrix,
    verticesIndices,
    cycle,
    candidate,
  };
}

function median(values) {
  const sorted = [...values].sort((a, b) => a - b);
  return sorted[Math.floor(sorted.length / 2)];
}

describe('R51-T029 isSafe scaling experiment', () => {
  it('measures isSafe for three increasing path lengths and verifies every result', () => {
    const measurements = SIZES.map((pathLength) => {
      const samplesNsPerCall = [];

      for (let repetition = 0; repetition < REPETITIONS; repetition += 1) {
        // A new deterministic input is constructed for every repetition.
        const input = makeInput(pathLength, BASE_SEED + pathLength * 10 + repetition);

        // Correctness is checked before timing begins.
        expect(isSafe(
          input.adjacencyMatrix,
          input.verticesIndices,
          input.cycle,
          input.candidate,
        )).toBe(true);

        let actual;
        const start = process.hrtime.bigint();
        for (let iteration = 0; iteration < ITERATIONS; iteration += 1) {
          actual = isSafe(
            input.adjacencyMatrix,
            input.verticesIndices,
            input.cycle,
            input.candidate,
          );
        }
        const elapsedNs = Number(process.hrtime.bigint() - start);

        // The result check is deliberately outside the timed interval.
        expect(actual).toBe(true);
        samplesNsPerCall.push(elapsedNs / ITERATIONS);
      }

      return {
        path_length_k: pathLength,
        repetitions: REPETITIONS,
        iterations_per_repetition: ITERATIONS,
        samples_ns_per_call: samplesNsPerCall,
        median_ns_per_call: median(samplesNsPerCall),
        range_ns_per_call: [
          Math.min(...samplesNsPerCall),
          Math.max(...samplesNsPerCall),
        ],
        expected_result: true,
      };
    });

    const outputPath = path.join(__dirname, 'measurements.json');
    fs.writeFileSync(outputPath, `${JSON.stringify({
      seed: BASE_SEED,
      sizes: SIZES,
      measurements,
      note: 'Only repeated isSafe calls are timed; input construction and correctness assertions are outside the timed interval.',
    }, null, 2)}\n`);
  });
});
