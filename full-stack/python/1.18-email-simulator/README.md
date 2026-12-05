# Email Simulator

A small command-line Python project that simulates users sending, reading, listing, and deleting emails. It is mainly an exercise in object-oriented design and string formatting with f-strings.

## Classes

- **`Email`** holds the sender, receiver, subject, body, timestamp, and read status.
  - `mark_as_read()` sets the email as read.
  - `display_full_email()` prints a boxed view of the email and marks it as read.
  - `__str__()` returns a one-line summary used in inbox listings.
- **`User`** has a name and an inbox.
  - `send_email()` creates an `Email` and delivers it to the receiver's inbox.
  - `check_inbox()`, `read_email()`, and `delete_email()` pass requests on to the user's inbox.
- **`Inbox`** stores a list of emails.
  - `receive_email()` adds an email.
  - `list_emails()` prints a numbered list, starting at 1.
  - `read_email(index)` and `delete_email(index)` take a 1-based number and handle empty inboxes and invalid numbers.

## Formatting techniques used

| Technique | Example | Where |
|---|---|---|
| Centered with fill character | `f"{' Email ':-^29}"` | Header and footer |
| Left-aligned fixed width | `f"{'From:':<10}"` | Email detail labels |
| Right-aligned width | `f"{i:>2}."` | Inbox numbering |
| Slicing plus width | `f"{self.subject[:15]:<15}"` | Subject column |
| Date formatting | `strftime('%Y-%m-%d %H:%M')` | Timestamps |
| Conditional expression | `'Read' if self.read else 'Unread'` | Email status |

## Running it

```bash
python main.py
```

The `main()` function creates two users, Tory and Ramy, sends a few emails, then shows Ramy's inbox, reads the first email, and deletes it.

## Example output

```text
Your Emails:
 1. [Unread] From: Tory       | Subject: Hello           | Time: 2026-12-05 12:00
 2. [Unread] From: Tory       | Subject: Quarterly budge | Time: 2026-12-05 12:00

----------- Email -----------
From:     Tory
To:       Ramy
Subject:  Hello
Received: 2026-12-05 12:00
Body:     Hi Ramy, just saying hello!
-----------------------------
```

## Notes

- Timestamps use `datetime.datetime.now()`, so the output times will vary.
- Subjects longer than 15 characters are truncated in the inbox list so the `Time` column stays aligned.