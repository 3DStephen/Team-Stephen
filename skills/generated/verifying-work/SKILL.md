---
name: verifying-work
description: Use before claiming any task is done. Proves each done-criterion with real evidence (run it, test it, trace it to the source) instead of reasoning that it should work.
---

# Verifying work

"It should work" isn't verification. Before you report done, check each criterion the way the person who asked would check it.

1. **List the done-criteria** from your brief. Verify each one directly, not a proxy for it.
2. **Use the strongest check available:**
   - **Code:** run the tests that cover the change, then exercise it as a user would (the command, the page, the API call). A green suite that never touches your change proves nothing about it.
   - **Reports:** trace every number and quote back to its source, and recompute totals and percentages.
   - **Actions in tools** (calendar, tickets, messages): read the result back from the tool. A "success" response isn't proof.
3. **Try to break it once:** empty input, a second run, another timezone, a user without permission.
4. **Keep the evidence** as you go (command and output, link, screenshot path) so your report can cite it.
5. **Can't verify something** because of missing access or no test environment? Say so in the report. Never fill the gap with "should".

If a check fails, fix the problem and verify again, or report the criterion as not met. Never change the check so it passes.
