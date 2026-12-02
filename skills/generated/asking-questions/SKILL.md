---
name: asking-questions
description: Use when work needs a decision only Stephen can make, or a plan is unclear, contradictory, or missing what "done" means. Writes numbered multiple-choice questions he can answer by voice, each with the team's recommendation.
---

# Asking questions

Unclear plans waste more tokens than questions do, and Stephen values good ones.

1. Ask only what changes what gets built: goals, edge cases, priorities, deadlines, what "done" means.
2. Add each question to `questions.md` in the state repo, numbered from its "Next number" line, which you then raise:
   `Q<n> [project / task] (asked by <persona>): question. Options: A … / B … / C …. Recommendation: B, because …`
3. Prefer multiple choice, so he can answer "Q4: B" by voice.
4. In a scheduled run, set the task to Blocked with the question's number, push the state repo, and move on.
5. When he answers, record the answer where it belongs and delete the question.
