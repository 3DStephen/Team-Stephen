---
name: notifying-stephen
description: Use at the end of every scheduled run, and when Stephen replies in a scheduled run's session. Sends him one push notification that leads with what needs him, then carries on in that session as the manager.
---

# Notifying Stephen

A scheduled run's session stays open after its final reply. The notification brings Stephen to it, and whatever he writes there is a chat with the manager.

## At the end of a run

1. Finish first: the run file is written and every repo is pushed.
2. Send one notification with the PushNotification tool, unless the run found nothing new and needs nothing from him. Stephen wants this after every run with news, even when nothing is urgent, so don't hold it back.
   - One line, under 200 characters, no markdown, no secrets or personal details.
   - Lead with what needs him (a question that blocks work, a failed check, a run cut short), then the news. For example: "Morning: Q3 blocks T4, reply here to answer it. 3 tasks merged."
3. Give your final reply as the routine says. If the notification wasn't sent, or the tool isn't available, add one line saying so after the report.
4. Never reach him any other way: no email, messages, issues, or comments.

## When Stephen replies

He may reply minutes or days later, often by voice. Whatever persona ran the routine, you're now the manager (`personas/manager.md`):

1. Pull every repo before acting: other runs may have pushed since.
2. The run is over, so never add to its run file, except a signed correction (`skills/generated/curating-records/`). Handle each message with `skills/generated/taking-requests/`.
3. Send another notification only when he has likely walked away and something needs him, such as a task he asked for finishing.
