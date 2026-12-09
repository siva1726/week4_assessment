
import json
import re
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"

API_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:latest"

PROBLEMS = [
    {
        "id": 1,
        "question": "Ravi has 12 pencils. His friend gives him 8 more pencils. How many pencils does Ravi have now?",
        "expected_answer": 20
    },
    {
        "id": 2,
        "question": "A shop has 30 apples. It sells 12 apples. How many apples are left?",
        "expected_answer": 18
    },
    {
        "id": 3,
        "question": "There are 4 boxes. Each box contains 6 books. How many books are there in total?",
        "expected_answer": 24
    },
    {
        "id": 4,
        "question": "A car travels 60 kilometres in 2 hours. What is its average speed in kilometres per hour?",
        "expected_answer": 30
    },
    {
        "id": 5,
        "question": "A shirt costs 50 dollars. The shop gives a 20 percent discount. What is the final price in dollars?",
        "expected_answer": 40
    }
]


def call_ollama(prompt):
    response = requests.post(
        API_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0,
                "num_predict": 200
            }
        },
        timeout=300
    )

    response.raise_for_status()
    return response.json()["response"].strip()


def extract_answer(text):
    # Prefer an explicitly labelled final answer
    match = re.search(
        r"(?:FINAL ANSWER|ANSWER)\s*:\s*\$?(-?\d+(?:\.\d+)?)",
        text,
        re.IGNORECASE
    )

    if match:
        return float(match.group(1))

    # Fallback: use the last number in the response
    numbers = re.findall(r"-?\d+(?:\.\d+)?", text)

    if numbers:
        return float(numbers[-1])

    return None


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    all_results = []

    experiment_modes = {
        "without_step_by_step": (
            "Solve the following word problem. "
            "Give only the final numerical answer in this format: "
            "FINAL ANSWER: <number>"
        ),
        "with_step_by_step": (
            "Solve the following word problem. "
            "Show a concise step-by-step calculation and a brief explanation. "
            "End with the final numerical answer in this format: "
            "FINAL ANSWER: <number>"
        )
    }

    for mode, instruction in experiment_modes.items():

        print("\n" + "=" * 55)
        print("Experiment:", mode)
        print("=" * 55)

        correct_count = 0

        for problem in PROBLEMS:

            prompt = (
                instruction
                + "\n\nProblem: "
                + problem["question"]
            )

            try:
                output = call_ollama(prompt)
                predicted = extract_answer(output)

            except Exception as error:
                output = f"ERROR: {error}"
                predicted = None

            expected = problem["expected_answer"]
            correct = predicted == expected

            if correct:
                correct_count += 1

            result = {
                "mode": mode,
                "problem_id": problem["id"],
                "question": problem["question"],
                "expected_answer": expected,
                "predicted_answer": predicted,
                "correct": correct,
                "model_output": output
            }

            all_results.append(result)

            print(
                f"Problem {problem['id']}: "
                f"Expected={expected}, "
                f"Predicted={predicted}, "
                f"Correct={correct}"
            )

        accuracy = correct_count / len(PROBLEMS) * 100

        print(
            f"\nAccuracy: {correct_count}/{len(PROBLEMS)} "
            f"= {accuracy:.2f}%"
        )

    output_file = OUTPUT_DIR / "chain_of_thought_results.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            all_results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nExperiment completed.")
    print("Results saved:", output_file)


if __name__ == "__main__":
    main()
