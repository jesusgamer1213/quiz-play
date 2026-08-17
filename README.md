# Quiz Game

A super minimal terminal-based quiz game in Python with score tracking and a per-question timer.

## Features

- Loads questions from a JSON file
- Randomized question order
- Per-question timer (default 15s)
- Final score summary

## Run

```bash
python3 quiz_game.py
```

## Customize

Edit `questions.json` to add your own questions:

```json
{
  "question": "Your question here?",
  "options": ["A", "B", "C", "D"],
  "answer": 1
}
```

`answer` is the 1-based index of the correct option.

Change the time limit by editing `TIME_LIMIT` in `quiz_game.py`.
