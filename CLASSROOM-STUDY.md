# Practical comparison kit for computer science and engineering

Compare two ways of introducing pair counting in higher education mathematics practicals for computer science and engineering. Use this as a pilot and report the study design with any findings.

## Procedure

1. Prepare equal-sized groups using random assignment where feasible. Assign anonymous IDs, keep the groups separate during instruction, and record absences or incomplete quizzes separately. Follow your institution's requirements for practical-session studies and consent.
2. Give each group the same example with four items and the same five minutes of instruction. Group A uses the standard pair-count formulas. Group B uses the half-step ruler and its grid. Explain the same three counting rules to both groups. Remove the instructional materials before the quiz.
3. Give both groups the quiz below, with the same five-minute limit. Record each learner's elapsed time in seconds, up to 300. Leave unanswered items blank in the CSV. Award one point per correct answer.
4. Run the grader and report each group's sample size, mean score, median time, and item errors. Share aggregate results and keep individual practical-session records private.

## Student quiz

1. A team has eight people. How many distinct two-person teams can you form if order does not matter?
2. You have five flavors. How many two-scoop choices are possible if a flavor may be repeated and scoop order does not matter?
3. With four symbols, how many two-symbol codes are possible if order matters and a symbol may be repeated?
4. Six runners enter a race. In how many ways can two distinct runners finish first and second?

## Answer key and data entry

Answers are 28, 15, 16, and 30. Common errors include counting ordered versions of an unordered pair, omitting repeated pairs, and allowing repetition where the items must be distinct.

Copy [study-example.csv](study-example.csv) and replace its synthetic rows with your own data. Keep the header. Use A or B for the group and enter whole-number answers or blanks. Run:

```sh
python3 grade_study.py study-example.csv
```

To sort wrong answers into error categories and report Hedges' g for score and time, run:

```sh
python3 error_taxonomy.py study-example.csv
```

The grader reports descriptive summaries. Differences from a small or non-randomized pilot can reflect group composition or instruction as well as the teaching method.
