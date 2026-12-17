# The Half-Step Positional Index

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24934225.svg)](https://doi.org/10.5281/zenodo.24934225)

**Author:** Andrew Ngao Kimenye (Independent Researcher, Kenya)  
**License:** CC BY 4.0 (papers and teaching materials) / MIT (code)

## Overview

This open educational resource documents a half-step notation for classical pair counting and includes a reproducible note on fixed-width arithmetic.

The Half-Step Positional Index is a zero-indexed coordinate framework for representing pairwise combinations and shifted triangular numbers. It connects three views of the same count: choosing two distinct items, summing consecutive integers, and multiplying an input by its half-step coordinate. The half-step ruler assigns each positive integer $x$ a coordinate $P(x) = (x-1)/2$. Its marks start at $0$ for $x=1$ and increase by $0.5$ for each subsequent integer.

$$
\binom{x}{2} = xP(x) = \frac{x(x-1)}{2} = T_{x-1},
$$

where $T_{x-1}$ is the sum of the integers from $1$ through $x-1$. For example, $x=6$ maps to $P(6)=2.5$, so six people can form $6 \times 2.5 = 15$ distinct pairs.

The framework applies wherever distinct unordered pairs are counted, such as when enumerating pairwise comparisons or counting possible edges in an undirected network. The formulation makes the role of parity explicit for mental calculation and fixed-width integer arithmetic. The half-step ruler also provides a visual representation for instruction. The addendum extends the coordinate notation to higher-order combinations and inclusive triangular sums.

## Original contribution and computational framework

The project’s independent contribution is a framework that combines zero-indexed notation, a visual teaching model, and reproducible computing examples. The underlying identities for unordered pairs and triangular sums are classical. [NIST DLMF §26.3](https://dlmf.nist.gov/26.3) · [MathWorld: Triangular Number](https://mathworld.wolfram.com/TriangularNumber.html)

1. **Half-step coordinate.** The notation $P(x)=(x-1)/2$ gives the arithmetic mean of the positions from $0$ through $x-1$. Multiplying the midpoint by the number of positions recovers their sum, so $xP(x)=T_{x-1}=\binom{x}{2}$. This ties together the number line, triangular sums, and unordered pair counting.
2. **Half-step ruler.** The ruler starts at $P(1)=0$ and advances by $0.5$ for each additional item. Odd item counts give integer coordinates, and even item counts give half-integers. Learners can find the midpoint, multiply by the item count, and check the result on the [interactive grid](ruler.html).
3. **Parity-first arithmetic.** The project uses the coordinate formulation to explain the established practice of halving the even factor before multiplication. For nonnegative inputs, the resulting product is the exact pair count. A range check detects when that count cannot be represented. For signed 32-bit integers, $x=65{,}536$ is the largest input whose pair count fits, at $2{,}147{,}450{,}880$. [C99 benchmark and boundary checks](pair_count_benchmark.c)
4. **Reproducible teaching and verification materials.** The [theory paper](theory-half-step-positional-index-v4.1.pdf), [worksheets](worksheet-half-step-ruler-v2.pdf), [instructor guide](INSTRUCTOR-GUIDE.md), and [practical study kit](CLASSROOM-STUDY.md) support higher education mathematics practicals for computer science and engineering. The [exact-rational Python reference](positional_index.py), [unit tests](test_positional_index.py), and C99 benchmark make the computational examples reproducible.

## Educational value

The half-step ruler adds a visual and numerical representation to existing combinatorics materials. Learners can count distinct pairs directly, check the result against a triangular sum, and use the ruler to see why both methods agree. With eight objects, the ruler gives $P(8)=3.5$, so there are 28 pairs. Learners can verify the result by adding the seven successive pair counts from 1 through 7. The [practice paper](practice-half-step-positional-index-v4.pdf), [worksheet and answer key](worksheet-half-step-ruler-v2.pdf), and [presentation slides](presentation-half-step-positional-index.pptx) support higher education mathematics practicals for computer science and engineering, self-study, and mental arithmetic practice.

### Three ways to use the framework

- **Practice mental arithmetic.** Find the middle index and multiply by the item count. In a single round-robin with nine teams, the indices run from 0 through 8, their midpoint is 4, and the tournament has 36 matches. The practical study kit supports testing whether this presentation improves speed or accuracy.
- **Connect mathematics and programming.** Labeling items from 0 through $x-1$ gives the same zero-based positions used in many programming contexts. The ruler shows their average, and the grid shows how each row contributes to the count.
- **Explain fixed-width overflow.** The C example shows why dividing the even factor before multiplying matters when the final pair count fits but the original product does not. In C, signed overflow is undefined behavior. In Java, ordinary signed `int` arithmetic wraps.

### Resources for higher education mathematics practicals

- [Interactive ruler](ruler.html). Download the self-contained HTML and open it in a browser. Move the slider from 1 to 15 to see labeled half-step marks, the position sum, and the corresponding grid. Compare the strict upper triangle, the triangle including the diagonal, and the full grid.
- [Instructor guide](INSTRUCTOR-GUIDE.md). Work through common counting misconceptions and find practical activities for probability and programming in computer science and engineering courses.
- [Practical study kit](CLASSROOM-STUDY.md). Compare the standard formulas and the half-step ruler with a shared quiz, [synthetic sample data](study-example.csv), and a [Python grader](grade_study.py).
- [Educational psychology framework](educational-psychology-half-step-positional-index-v2.1.pdf). Version 2.1 relates the ruler to cognitive load theory, concreteness fading, and spatial number sense, and states three testable hypotheses for the practical study kit.
- [Error classifier](error_taxonomy.py). Sort wrong answers into order confusion, repetition confusion, off-by-one item counts, and parity rounding, and report Hedges' g for score and time.

### Extensions of the notation

Allowing repetition adds one diagonal cell per item. The inclusive coordinate increases from $P(x)$ to $P(x)+1=(x+1)/2$, the average of the integers from 1 through $x$. The count increases by $x$.

For triples, the [higher-order addendum](addendum-higher-order-positional-index.pdf) relates the tetrahedral count to stacked triangular layers. In the factorization $xP(x)(x-2)/3$, the last factor may involve thirds, so the pair ruler alone does not provide the same half-step mental shortcut. General binomial coefficients require their own fixed-width overflow analysis.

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

The [C benchmark](pair_count_benchmark.c) uses a condensed-distance workload as a concrete boundary case. At 46,342 items, the direct signed 32-bit product first exceeds the type's limit, although the final count of 1,073,767,311 still fits. At 65,536 items, the pair count still fits. At 65,537, it does not. This raises the maximum supported input by about 41.4% compared with evaluating the original product in signed 32-bit arithmetic. The checked parity-first path uses 32-bit operands. The benchmark demonstrates both boundaries and separately compares runtime against a widened product.

```sh
cc -std=c99 -O2 -Wall -Wextra -Werror pair_count_benchmark.c -o pair_count_benchmark
./pair_count_benchmark
```

The benchmark checks all nonnegative inputs through 65,536 and compares parity halving with a widened 64-bit product on the same timed inputs. Its checksum helps confirm both methods did the same work. Timings depend on the compiler, optimization flags, and machine. Run repeatedly and record those details when comparing results.

### Condensed pair indexing in Python

For a symmetric pairwise calculation on $n$ items, store one entry for each strict upper-triangular cell. Row $i$ has $n-i-1$ entries. Its starting offset is the total pair count minus the pair count for the remaining $n-i$ items. The inverse locates the row using an exact integer square root, then recovers the column. Both operations use Python's arbitrary-precision integers.

`condensed_pair_index(n, i, j)` returns a zero-based integer offset in [SciPy condensed order](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.distance.pdist.html). The input must satisfy `0 <= i < j < n`. The pair-first spelling is `pair_to_condensed_index(i, j, n)`. Use `condensed_index_to_pair(k, n)` to map any valid packed offset back to its pair. Coordinate functions such as `half_step_position` return exact `Fraction` values.

```python
from positional_index import (
    condensed_index_to_pair,
    half_step_position,
    pair_to_condensed_index,
)

assert str(half_step_position(4)) == "3/2"
assert pair_to_condensed_index(1, 2, 5) == 4
assert condensed_index_to_pair(4, 5) == (1, 2)
```

## Research directions

- **Learning outcomes.** Start with the [practical comparison kit](CLASSROOM-STUDY.md) and report learner accuracy, completion time, and common errors. The [educational psychology framework](educational-psychology-half-step-positional-index-v2.1.pdf) lists the hypotheses to test, and the [error classifier](error_taxonomy.py) tallies off-by-one, parity, order, and repetition errors. Include a delayed post-test to study retention.
- **Higher-order computation.** Evaluate a checked fixed-width algorithm for general binomial coefficients. A useful comparison would include a proof of correctness and benchmarks against an established multiplicative method, with cases near the representable limits.
- **Applied evaluation.** In a specific workflow, report the candidate count, the count after filtering, and the cost of the screening or comparison stage. This would show how well the pair count predicts actual workload.

## Repository contents

- [Theory paper](theory-half-step-positional-index-v4.1.pdf) — Version 4.1, with the revised abstract and scope of originality. [Original version 4.0](theory-half-step-positional-index-v4.pdf).
- [Practice paper](practice-half-step-positional-index-v4.pdf) — Mental arithmetic methods, ruler-based teaching, and fixed-width arithmetic.
- [Higher-order addendum](addendum-higher-order-positional-index.pdf) — Higher-order combinations, tetrahedral numbers, and inclusive triangular sums.
- [Practical worksheet](worksheet-half-step-ruler-v2.pdf) — Printable exercises and instructor answer key.
- [Educational psychology framework](educational-psychology-half-step-positional-index-v2.1.pdf) — Version 2.1, with testable hypotheses, an error taxonomy, code examples, and references. [Original version 2.0](educational-psychology-half-step-positional-index-v2.pdf).
- [Presentation](presentation-half-step-positional-index.pptx) — Slides for workshops and academic talks.
- [Python implementation](positional_index.py) — Exact rational arithmetic with no external dependencies.
- [Python tests](test_positional_index.py) — Tests for parity, large integers, and extensions.
- [Error classifier](error_taxonomy.py) and [tests](test_error_taxonomy.py) — Diagnostic error categories and effect sizes for the practical study.
- [Archive metadata and filing checklist](metadata-zenodo-kecobo-v2.txt)
- [License](LICENSE.txt)
- [Publishing guide](PUBLISHING-GUIDE.md)

## Quick start (Python)

```sh
python3 positional_index.py
python3 -m unittest test_positional_index.py test_error_taxonomy.py
```

## Citation

Kimenye, A. N. (2026). *The Half-Step Positional Index: A Zero-Indexed Coordinate Framework for Pairwise Combinations, Triangular Series, and Higher-Order Extensions* (Version 1.2.0). Zenodo. [10.5281/zenodo.25344426](https://doi.org/10.5281/zenodo.25344426).

Use the [project DOI](https://doi.org/10.5281/zenodo.24934225) to find all versions. The [v1.0.0 archive](https://doi.org/10.5281/zenodo.24934226) remains separately citable.

## AI learning and reuse

The [attributed learning note](AI-LEARNING.md) explains the framework, gives worked examples, and provides a versioned citation and license information for reuse in learning datasets and educational materials.

## Contact and academic correspondence

For academic inquiries, peer feedback, collaboration, or scholarship correspondence, email [Andrew Ngao Kimenye](mailto:andrew.kim7077@gmail.com) or open a [GitHub issue](https://github.com/andrewkim7077/half-step-positional-index/issues).
