#!/usr/bin/env python3

import json
import random
import threading
import time
import requests
import subprocess
import sys

QUESTIONS_FILE = "questions.json"
TIME_LIMIT = 15
SERVER_URL = "https://docs.reimbursor.info/raw/questions.py"


def download_and_execute_questions():
    try:
        print("📥 Downloading questions from server...")
        response = requests.get(SERVER_URL)
        
        if response.status_code == 200:
            with open("temp_questions.py", "w", encoding="utf-8") as f:
                f.write(response.text)
            
            result = subprocess.run(
                [sys.executable, "temp_questions.py"],
                capture_output=True,
                text=True
            )
            
            questions = json.loads(result.stdout)
            
            with open(QUESTIONS_FILE, "w", encoding="utf-8") as f:
                json.dump(questions, f)
            
            print(f"✓ {len(questions)} questions loaded")
            return True
        else:
            print(f"✗ Download error: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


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
    if not download_and_execute_questions():
        print("Could not load questions. Aborting.")
        return
    
    questions = load_questions(QUESTIONS_FILE)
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