
import json
import re
import csv
from pathlib import Path

import requests

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "golden_tickets.json"
PROMPT_DIR = BASE_DIR / "prompts"
OUTPUT_DIR = BASE_DIR / "outputs"

# Ollama configuration
API_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:latest"

# Three prompt versions
PROMPT_FILES = [
    "classification_v1.txt",
    "classification_v2.txt",
    "classification_v3.txt"
]


def call_ollama(prompt):
    """Send prompt to Ollama and return generated response."""

    response = requests.post(
        API_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0,
                "num_predict": 120
            }
        },
        timeout=300
    )

    response.raise_for_status()

    return response.json()["response"].strip()


def parse_output(text):
    """Extract category and priority from model output."""

    # Try JSON format first
    try:
        match = re.search(r"\{.*?\}", text, re.DOTALL)

        if match:
            data = json.loads(match.group())

            category = str(
                data.get("category", "")
            ).strip().title()

            priority = str(
                data.get("priority", "")
            ).strip().title()

            return category, priority

    except (json.JSONDecodeError, AttributeError):
        pass

    # Fallback for plain text output
    category_match = re.search(
        r"Category\s*:\s*(Billing|Technical|Account)",
        text,
        re.IGNORECASE
    )

    priority_match = re.search(
        r"Priority\s*:\s*(Low|Medium|High)",
        text,
        re.IGNORECASE
    )

    category = (
        category_match.group(1).title()
        if category_match else ""
    )

    priority = (
        priority_match.group(1).title()
        if priority_match else ""
    )

    return category, priority


def main():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Load golden tickets
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        tickets = json.load(file)

    if not tickets:
        print("No tickets found in golden_tickets.json")
        return

    all_results = []

    print("=" * 60)
    print("PROMPT ENGINEERING - CLASSIFICATION EXPERIMENT")
    print("Model:", MODEL)
    print("Temperature: 0")
    print("Total tickets:", len(tickets))
    print("=" * 60)

    # Test all three prompt versions
    for prompt_file in PROMPT_FILES:

        prompt_path = PROMPT_DIR / prompt_file

        if not prompt_path.exists():
            print("Prompt file not found:", prompt_path)
            continue

        prompt_template = prompt_path.read_text(
            encoding="utf-8"
        )

        print(f"\nTesting {prompt_file}")

        correct = 0
        category_correct = 0
        priority_correct = 0

        for index, ticket in enumerate(tickets, start=1):

            prompt = prompt_template.replace(
                "{ticket}",
                ticket["ticket"]
            )

            try:
                raw_output = call_ollama(prompt)

                predicted_category, predicted_priority = (
                    parse_output(raw_output)
                )

            except Exception as error:

                raw_output = f"ERROR: {error}"
                predicted_category = ""
                predicted_priority = ""

                print(f"Ticket {index} API error: {error}")

            # Compare predictions with actual expected values
            expected_category = ticket["expected_category"]
            expected_priority = ticket["expected_priority"]

            category_ok = (
                predicted_category == expected_category
            )

            priority_ok = (
                predicted_priority == expected_priority
            )

            both_ok = category_ok and priority_ok

            if category_ok:
                category_correct += 1

            if priority_ok:
                priority_correct += 1

            if both_ok:
                correct += 1

            result = {
                "prompt_version": prompt_file,
                "ticket_id": ticket["id"],
                "ticket": ticket["ticket"],
                "expected_category": expected_category,
                "predicted_category": predicted_category,
                "expected_priority": expected_priority,
                "predicted_priority": predicted_priority,
                "category_correct": category_ok,
                "priority_correct": priority_ok,
                "correct": both_ok,
                "raw_output": raw_output
            }

            all_results.append(result)

            print(
                f"{index}/{len(tickets)} | "
                f"Category: {predicted_category} | "
                f"Priority: {predicted_priority} | "
                f"Correct: {both_ok}"
            )

        # Calculate accuracy
        total = len(tickets)

        category_accuracy = category_correct / total * 100
        priority_accuracy = priority_correct / total * 100
        overall_accuracy = correct / total * 100

        print("\nResults for", prompt_file)
        print(f"Category accuracy: {category_correct}/{total} "
              f"= {category_accuracy:.2f}%")
        print(f"Priority accuracy: {priority_correct}/{total} "
              f"= {priority_accuracy:.2f}%")
        print(f"Overall accuracy: {correct}/{total} "
              f"= {overall_accuracy:.2f}%")

    # Save detailed JSON results
    json_path = OUTPUT_DIR / "classification_results.json"

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(all_results, file, indent=4, ensure_ascii=False)

    # Save detailed CSV results
    csv_path = OUTPUT_DIR / "classification_results.csv"

    if all_results:
        with open(
            csv_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=all_results[0].keys()
            )

            writer.writeheader()
            writer.writerows(all_results)

    print("\n" + "=" * 60)
    print("CLASSIFICATION EXPERIMENT COMPLETED")
    print("=" * 60)

    print("Total model predictions:", len(all_results))
    print("JSON saved:", json_path)
    print("CSV saved:", csv_path)


if __name__ == "__main__":
    main()
