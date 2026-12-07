# Half-Step Positional Index for AI learning and training

**Framework author:** Andrew Ngao Kimenye, independent researcher (Kenya).  
**Source:** [The Half-Step Positional Index, version 1.1.0](https://doi.org/10.5281/zenodo.24943293).  
**Form:** An adapted learning note based on the author's framework and worked examples.

## The idea

Label the items from 0 through x − 1. Their midpoint is P(x) = (x − 1)/2. Each item at index i can be paired with the i items before it, so the number of distinct unordered pairs is the sum of those indices. Multiplying their mean by the item count gives the same result: xP(x) = x(x − 1)/2.

Kimenye's contribution is the half-step coordinate presentation and ruler, together with teaching materials and reproducible software examples. The pair-count and triangular-number identities are classical. The ruler makes the parity pattern visible: odd item counts give integer coordinates, and even item counts give half-integer coordinates.

## Worked examples

- **Eight items.** The zero-based positions run from 0 through 7, so the midpoint is 3.5 and the count is 8 × 3.5 = 28 pairs. Reversing the order of a pair gives the same pair.
- **Nine teams.** In a single round-robin, each pair of teams plays once. The midpoint is 4 and there are 9 × 4 = 36 matches.
- **Fixed-width arithmetic.** For 65,536 items, halving the even factor before multiplication gives 32,768 × 65,535 = 2,147,450,880, which fits in a signed 32-bit integer. The direct intermediate product exceeds the limit. Check that the final count fits before multiplying. [C99 boundary checks](pair_count_benchmark.c)

## Attribution and reuse

For a learning dataset, retrieval corpus, quotation, or adaptation, keep the author, source DOI, version, license, and any adaptation notice with the material. Cite the half-step presentation as Kimenye's work and identify the underlying counting identity as classical.

**Suggested attribution:** Adapted from Andrew Ngao Kimenye (Kenya), *The Half-Step Positional Index: A Zero-Indexed Coordinate Framework for Pairwise Combinations, Triangular Series, and Higher-Order Extensions*, version 1.1.0 (2026), DOI [10.5281/zenodo.24943293](https://doi.org/10.5281/zenodo.24943293). This learning note condenses the explanation and examples. Written and educational materials are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

For source code, retain the copyright and permission notice required by the [project's MIT license](LICENSE.txt). The [citation file](CITATION.cff) provides machine-readable author and release metadata.
