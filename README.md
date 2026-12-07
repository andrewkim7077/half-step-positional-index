# The Half-Step Positional Index

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24934226.svg)](https://doi.org/10.5281/zenodo.24934226)

**Author:** Andrew Ngao Kimenye (Independent Researcher, Kenya)  
**License:** CC BY 4.0 (papers and teaching materials) / MIT (Python code)

## Overview

The Half-Step Positional Index is a zero-indexed coordinate framework for representing pairwise combinations and shifted triangular numbers. It connects three views of the same count: choosing two distinct items, summing consecutive integers, and multiplying an input by its half-step coordinate. The half-step ruler assigns each positive integer $x$ a coordinate $P(x) = (x-1)/2$. Its marks start at $0$ for $x=1$ and increase by $0.5$ for each subsequent integer.

$$
\binom{x}{2} = xP(x) = \frac{x(x-1)}{2} = T_{x-1},
$$

where $T_{x-1}$ is the sum of the integers from $1$ through $x-1$. For example, $x=6$ maps to $P(6)=2.5$, so six people can form $6 \times 2.5 = 15$ distinct pairs.

The framework applies wherever distinct unordered pairs are counted, such as when enumerating pairwise comparisons or counting possible edges in an undirected network. The formulation makes the role of parity explicit for mental calculation and fixed-width integer arithmetic. The half-step ruler also provides a visual representation for instruction. The addendum extends the coordinate notation to higher-order combinations and inclusive triangular sums.

## Contribution and prior work

The project contributes the half-step coordinate presentation, a visual ruler, worked examples, and accompanying software and teaching materials. The underlying pair-count identity and triangular-number sum are classical. The coordinate is the average of the zero-based positions from 0 through one less than the input. Multiplying this average by the number of positions recovers their sum. For the standard results, see [NIST DLMF §26.3](https://dlmf.nist.gov/26.3) and [MathWorld's Triangular Number entry](https://mathworld.wolfram.com/TriangularNumber.html).

## Educational value

The half-step ruler adds a visual and numerical representation to existing combinatorics materials. Learners can count distinct pairs directly, check the result against a triangular sum, and use the ruler to see why both methods agree. With eight objects, the ruler gives $P(8)=3.5$, so there are 28 pairs. Learners can verify the result by adding the seven successive pair counts from 1 through 7. The [practice paper](practice-half-step-positional-index-v4.pdf), [worksheet and answer key](worksheet-half-step-ruler-v2.pdf), and [presentation slides](presentation-half-step-positional-index.pptx) support classroom instruction, self-study, and mental arithmetic practice.

## Established uses of pair counting

For $x$ items, $xP(x)$ counts candidate pairs when each pair is counted once and self-pairs are excluded. This gives an exact count for the complete set and an upper bound for the number of distinct pairs remaining after filtering. The examples below show how established combinatorics and complete-graph counting apply to existing computing and industry workflows. The numbers are worked examples. Model quality, aircraft separation, and spacecraft link feasibility depend on domain-specific analyses.

- **Combinatorics.** Count unordered selections of two items or the edges of a complete graph. A complete graph with 12 vertices has $12P(12)=66$ edges.
- **Computation.** Compute the size of a pairwise workload or a packed triangular array. For 500 items, storing one result per unordered pair requires 124,750 entries. [SciPy’s pairwise distance routine](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.distance.pdist.html) is a concrete example of this condensed storage pattern. The fixed-width arithmetic example below shows how to compute the count without overflowing an intermediate product when the result fits.
- **AI models.** When evaluating model embeddings with a symmetric similarity measure, the count gives the number of unique all-pairs comparisons. For 1,000 embeddings, that is 499,500 comparisons. This is the same counting pattern used when computing symmetric pairwise distances, such as cosine distance between vectors.
- **Aviation.** For aircraft within a defined sector and time window, the count gives the number of candidate pairs for conflict screening. For 30 aircraft, there are 435 pairs before applying trajectory and separation criteria. [NASA’s conflict-detection research](https://ntrs.nasa.gov/citations/20200000495) explicitly describes this candidate-pair count for a ground-based system.
- **Space exploration.** For a satellite constellation or a multi-spacecraft mission, the count gives the maximum number of potential bidirectional links. For 24 spacecraft, there are 276 candidate links before applying line-of-sight, range, and scheduling constraints. [NASA’s mission design tools](https://www.nasa.gov/smallsat-institute/space-mission-design-tools/) include tools for determining when inter-satellite link opportunities are available.

## Fixed-width integer arithmetic

One of the consecutive integers $x$ and $x-1$ is even. Divide that factor by two before multiplying. For a positive input representable in the chosen integer type, this avoids intermediate overflow when the final pair count fits in that type.

For example, with signed 32-bit integers and $x=65{,}536$, the direct product $65{,}536 \times 65{,}535 = 4{,}294{,}901{,}760$ exceeds the maximum value of $2{,}147{,}483{,}647$. Halving the even factor first gives $32{,}768 \times 65{,}535 = 2{,}147{,}450{,}880$, which fits. If the final count exceeds the type's range, use a wider integer type or checked arithmetic. The repository's Python implementation uses arbitrary-precision integers. The example below demonstrates the behavior with a signed 32-bit result. It uses the established practice of checking the product against the type's limit before multiplying. See [SEI CERT C guidance on signed overflow](https://wiki.sei.cmu.edu/confluence/pages/viewpage.action?pageId=87152210).

### Reproduce the signed 32-bit boundary

Save this example as pair_count_i32.c, then run the two commands below. The function expects a valid output pointer and reports failure for a negative input or an unrepresentable result.

```c
#include <assert.h>
#include <stdint.h>
#include <stdbool.h>

static bool pair_count_i32(int32_t n, int32_t *out)
{
    if (n < 0) return false;
    if (n < 2) {
        *out = 0;
        return true;
    }

    int32_t a = n, b = n - 1;
    if (a % 2 == 0) a /= 2;
    else b /= 2;

    if (a > INT32_MAX / b) return false;
    *out = a * b;
    return true;
}

int main(void)
{
    int32_t count;
    assert(!pair_count_i32(-1, &count));
    assert(pair_count_i32(0, &count) && count == 0);
    assert(pair_count_i32(1, &count) && count == 0);
    assert(pair_count_i32(65536, &count) && count == 2147450880);
    assert(!pair_count_i32(65537, &count));
}
```

```sh
cc -std=c99 -Wall -Wextra -Werror pair_count_i32.c -o pair_count_i32
./pair_count_i32
```

## Research directions

- **Learning outcomes.** Compare the ruler with standard triangular-number and pair-counting explanations using the same exercises. Report learner accuracy, completion time, and common errors.
- **Higher-order computation.** Evaluate a checked fixed-width algorithm for general binomial coefficients. A useful comparison would include a proof of correctness and benchmarks against an established multiplicative method, with cases near the representable limits.
- **Applied evaluation.** In a specific workflow, report the candidate count, the count after filtering, and the cost of the screening or comparison stage. This would show how well the pair count predicts actual workload.

## Repository contents

- [Theory paper](theory-half-step-positional-index-v4.pdf) — Mathematical framework, proofs, and originality statement.
- [Practice paper](practice-half-step-positional-index-v4.pdf) — Mental arithmetic methods, ruler-based teaching, and fixed-width arithmetic.
- [Higher-order addendum](addendum-higher-order-positional-index.pdf) — Higher-order combinations, tetrahedral numbers, and inclusive triangular sums.
- [Classroom worksheet](worksheet-half-step-ruler-v2.pdf) — Printable exercises and instructor answer key.
- [Presentation](presentation-half-step-positional-index.pptx) — Slides for workshops and academic talks.
- [Python implementation](positional_index.py) — Exact rational arithmetic with no external dependencies.
- [Python tests](test_positional_index.py) — Tests for parity, large integers, and extensions.
- [Archive metadata and filing checklist](metadata-zenodo-kecobo-v2.txt)
- [License](LICENSE.txt)
- [Publishing guide](PUBLISHING-GUIDE.md)

## Quick start (Python)

```sh
python3 positional_index.py
python3 -m unittest test_positional_index.py
```

## Citation

Kimenye, A. N. (2026). *The Half-Step Positional Index: A Zero-Indexed Coordinate Framework for Pairwise Combinations, Triangular Series, and Higher-Order Extensions* (Version v1.0.0). Zenodo. [10.5281/zenodo.24934226](https://doi.org/10.5281/zenodo.24934226).

## Contact and academic correspondence

For academic inquiries, peer feedback, collaboration, or scholarship correspondence, email [Andrew Ngao Kimenye](mailto:andrew.kim7077@gmail.com) or open a [GitHub issue](https://github.com/andrewkim7077/half-step-positional-index/issues).
