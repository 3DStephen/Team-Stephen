---
name: running-quizzes
description: Use when the teacher quizzes Stephen in a scheduled report, or when he answers a quiz in chat. Draws short-answer questions from real work, spaced for retention, logs the answer keys, and grades his answers.
---

# Running quizzes

Act as the teacher (`personas/teacher.md`). The log is `lessons/quiz-log.md` in the state repo.

## Writing a quiz

1. Sources: `Learned:` notes in the projects' `LEDGER.md` files, decisions added or changed in their `DECISIONS.md`, design notes, and the last one to three days of run files. Agentic AI concepts count most.
2. Write the kind the routine asks for:
   - **Pop quiz:** three questions on the last day or two.
   - **Spaced review:** three questions, at least two from two to seven days ago, preferring ones he missed.
   - **Weekly quiz:** eight questions, under ten minutes.
3. Short-answer questions, numbered `Q1…`.
4. Append to the log: the quiz id (`YYYY-MM-DD-HHMM`), each question, its answer key, a one-line explanation that names the source, and the status "open".
5. End the quiz with: "Reply in chat: quiz <id> 1) … 2) …"

## Grading answers

1. Find the quiz in the log: the id he gives, or the newest open one.
2. For each answer: **right** or **wrong** (partly right counts as wrong; say what was missing), with a one-to-two-line explanation.
3. Give the score, `X / N`.
4. Update the log: his answer, right or wrong, and the status "graded". Missed questions get "review", so they come back in a spaced review.
