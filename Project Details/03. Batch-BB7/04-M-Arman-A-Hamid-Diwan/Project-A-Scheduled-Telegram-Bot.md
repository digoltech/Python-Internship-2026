# Project A: Scheduled Telegram Bot

## Student and project

- **Student:** M Arman A Hamid Diwan
- **Enrollment number:** 2410040423
- **Project type:** Python bot

## Purpose and expected result

The bot sends reminders, reports, or notifications to people who have subscribed to it. Users can choose a message or schedule, and the bot sends it at the configured time. The bot should provide clear subscription controls and avoid messaging people who have not opted in.

## Main features

- Start the bot and explain available commands.
- Let a user subscribe, unsubscribe, or view their settings.
- Create a reminder with a message and date/time.
- Send a scheduled notification and record its result.
- Handle invalid dates, delivery errors, and stopped subscriptions.

## Technology stack and libraries

| Technology or library | Role |
|---|---|
| Python 3 | Implements bot commands, scheduling, and message handling. |
| `python-telegram-bot` | Connects to Telegram's Bot API and handles updates and messages. |
| `APScheduler` | Optional scheduler for reminders that must survive application restarts when paired with persistent storage. |
| `sqlite3` | Python standard-library database for subscriptions and scheduled jobs. |
| `logging` and `datetime` | Record events and handle schedule times. |
| Environment variables | Store the bot token outside the source code. |

For a small demo, an in-memory scheduler can work while the process runs, but it loses pending jobs when stopped. For persistent reminders, store jobs and reload them at startup. Use a clear timezone policy and never print the bot token in logs.

## Documentation details

Document bot creation, secure token setup, commands, subscription consent, time zone behavior, and how to run or stop the bot. Explain whether schedules persist after restart and what delivery failures mean. Include a privacy note describing what user identifiers and reminder data are stored and how users can unsubscribe.

## Flows

### Subscribe and schedule a reminder

```mermaid
flowchart TD
    A[User starts bot] --> B[Read command help]
    B --> C[Subscribe]
    C --> D[Enter reminder message and time]
    D --> E[Validate time and content]
    E --> F{Input valid?}
    F -->|No| G[Ask user to correct it]
    G --> D
    F -->|Yes| H[Save scheduled job]
    H --> I[Send reminder at due time]
```

### Delivery and unsubscribe

```mermaid
flowchart TD
    A[Reminder becomes due] --> B[Check subscription status]
    B --> C{Still subscribed?}
    C -->|No| D[Cancel or skip delivery]
    C -->|Yes| E[Send Telegram message]
    E --> F{Message sent?}
    F -->|Yes| G[Record success]
    F -->|No| H[Record error for review]
    G --> I[Keep or complete schedule]
    H --> I
```

## Use cases

- A student receives a scheduled study reminder.
- A subscribed team member receives a daily status report.
- A group receives an opt-in event notification.

## Completion checks

- Users can subscribe and unsubscribe through documented commands.
- Invalid or past schedule times are rejected with an explanation.
- Time zone assumptions are visible to users.
- The bot recovers scheduled jobs after restart if persistence is claimed.
- Tokens are read from configuration and are never committed or logged.
