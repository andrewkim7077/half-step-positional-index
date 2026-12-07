# The Half-Step Positional Index

[![DOI](https://zenodo.org)](https://doi.org)

**Author:** ANDREW NGAO KIMENYE (Independent Researcher — Kenya)  
**License:** CC BY 4.0 (Papers & Pedagogical Materials) / MIT (Python Code)

## Overview
The **Half-Step Positional Index** $P(x)$ is a zero-indexed coordinate framework for evaluating pairwise combinations $\binom{x}{2} = \frac{x(x - 1)}{2}$ and shifted triangular numbers $T_{x-1}$:

$$P(x) = 0.5(x - 1) = \frac{x - 1}{2} \quad \Longrightarrow \quad \binom{x}{2} = x \cdot P(x)$$

By mapping counting numbers $x \ge 1$ onto a coordinate ruler starting at $0$ and incrementing by $+0.5$, this framework reveals direct parity divisibility rules, enables rapid mental calculation, eliminates intermediate integer overflow in software, and extends naturally to higher-order combinations $P_k(x)$ and inclusive triangular sums $P^+(x)$.

## Repository Contents
1. `theory-half-step-positional-index-v4.pdf` — Formal mathematical monograph, proof, and originality statement.
2. `practice-half-step-positional-index-v4.pdf` — Mental arithmetic protocols, dual-track ruler pedagogy, and overflow-safe systems design.
3. `addendum-higher-order-positional-index.pdf` — Generalization to $k$-order indices $P_k(x)$, 3D tetrahedral numbers $P_3(x)$, and forward-shifted sums $P^+(x)$.
4. `worksheet-half-step-ruler-v2.pdf` — Printable classroom worksheet and instructor answer key.
5. `presentation-half-step-positional-index.pptx` — Widescreen presentation deck for workshops and academic talks.
6. `positional_index.py` — Zero-dependency Python implementation using exact rational arithmetic.
7. `test_positional_index.py` — Automated `unittest` suite verifying parity rules, large integers, and extensions.
8. `metadata-zenodo-kecobo-v2.txt` — Archival abstract and filing checklist for Zenodo DOI and KECOBO copyright registration.
9. `LICENSE.txt` — Dual CC BY 4.0 and MIT open-access license.
10. `PUBLISHING-GUIDE.md` — Step-by-step instructions for GitHub, Zenodo, and KECOBO submission.

## Quick Start (Python)
```bash
python3 positional_index.py
python3 -m unittest test_positional_index.py
```

## Citation
>Kimenye, Andrew Ngao. (2026). *The Half-Step Positional Index: A Zero-Indexed Coordinate Framework for Pairwise Combinations, Triangular Series, and Higher-Order Extensions* (v1.0.0). Zenodo. https://doi.org

## Contact & Academic Correspondence

For academic inquiries, peer feedback, collaboration, or scholarship correspondence, please reach out directly or open an issue in this repository:

* **Author:** Andrew Ngao Kimenye (Independent Researcher — Nairobi, Kenya)
* **Email:** [andrew.kim7077@gmail.com](mailto:andrew.kim7077@gmail.com)
* **Zenodo Archive:** [https://doi.org](https://doi.org)

