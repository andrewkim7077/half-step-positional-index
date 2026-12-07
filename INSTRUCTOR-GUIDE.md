# Instructor guide

Use the [interactive ruler](ruler.html) and [printable worksheet](worksheet-half-step-ruler-v2.pdf) to connect a counting rule, a grid, and a numerical shortcut. Download the HTML and open it in a browser. It works offline.

## Common misconceptions

Label the rows and columns A, B, C, D. Each cell represents choosing the row item first and the column item second.

| Counting rule | Grid region | Count for four items |
| --- | --- | ---: |
| Unordered, distinct items | Strict upper triangle | 6 |
| Unordered, repetition allowed | Upper triangle including the diagonal | 10 |
| Ordered, repetition allowed | Entire grid | 16 |

Ask whether AB and BA represent the same outcome and whether AA is allowed. For unordered distinct pairs, the row counts are 3, 2, 1, 0. Their average is 1.5, the half-step coordinate. Allowing repetition adds one cell per row, so the coordinate increases to 2.5. For ordered pairs with repetition, every row contains four cells.

As a transfer question, ask students to count ordered pairs of distinct items. Both off-diagonal triangles count, yielding 12. The formula is x(x − 1).

## Where to use it

- **Mathematics.** Use the grid when introducing counting, number patterns, or probability. Ask students to explain how order and repetition affect the number of outcomes.
- **Introductory programming.** Use the grid to practice nested loops and zero-based indexing. Compare visiting every cell with visiting only the cells where the row index is less than the column index.
