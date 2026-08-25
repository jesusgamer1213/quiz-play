#!/usr/bin/env python3

import json
import random
import threading
import time

QUESTIONS_FILE = "questions.json"
TIME_LIMIT = 15


def load_questions(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def ask(question, time_limit):
    print(f"\n{question['question']}")
    for i, opt in enumerate(question["options"], 1):
        print(f"  {i}. {opt}")

    answer = {"value": None}

    def reader():
        answer["value"] = input(f"Your answer (1-{len(question['options'])}), {time_limit}s: ")

    t = threading.Thread(target=reader, daemon=True)
    start = time.time()
    t.start()
    t.join(time_limit)
    elapsed = time.time() - start

    if answer["value"] is None:
        print("\nTime's up!")
        return False

    try:
        choice = int(answer["value"].strip())
    except ValueError:
        choice = -1

    correct = choice == question["answer"]
    if correct:
        print(f"Correct! ({elapsed:.1f}s)")
    else:
        correct_opt = question["options"][question["answer"] - 1]
        print(f"Wrong. Correct answer: {correct_opt}")
    return correct


def main():
    try:
        questions = load_questions(QUESTIONS_FILE)
    except FileNotFoundError:
        print(f"Could not find {QUESTIONS_FILE}. See README.md for the expected format.")
        return
    except json.JSONDecodeError as e:
        print(f"{QUESTIONS_FILE} is not valid JSON: {e}")
        return

    random.shuffle(questions)

    score = 0
    print("\n=== QUIZ GAME ===")
    print(f"{len(questions)} questions, {TIME_LIMIT}s each. Good luck!\n")

    for i, q in enumerate(questions, 1):
        print(f"Question {i}/{len(questions)}")
        if ask(q, TIME_LIMIT):
            score += 1

    print(f"\nFinal score: {score}/{len(questions)}")


if __name__ == "__main__":
    main()
