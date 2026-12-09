
import json
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"

API_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:latest"

CREATIVE_PROMPT = """
Write a short creative story in 4 to 5 sentences.

Topic: A robot visits a village for the first time.
Make the story interesting, imaginative and original.
Return only the story.
"""

RUNS = 5


def call_ollama(prompt, temperature, top_p):
    response = requests.post(
        API_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": temperature,
                "top_p": top_p,
                "num_predict": 150
            }
        },
        timeout=300
    )

    response.raise_for_status()

    return response.json()["response"].strip()


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    all_results = []

    # Experiment A:
    # Compare temperature while keeping top_p fixed at 0.95
    temperature_values = [0, 0.7, 1.2]

    print("=" * 60)
    print("EXPERIMENT A: TEMPERATURE COMPARISON")
    print("Fixed top_p = 0.95")
    print("=" * 60)

    for temperature in temperature_values:

        outputs = []

        print(f"\nTemperature: {temperature}")

        for run in range(1, RUNS + 1):

            try:
                result = call_ollama(
                    CREATIVE_PROMPT,
                    temperature,
                    0.95
                )

            except Exception as error:
                result = f"ERROR: {error}"

            outputs.append(result)

            all_results.append({
                "experiment": "temperature",
                "temperature": temperature,
                "top_p": 0.95,
                "run": run,
                "output": result
            })

            print(f"Run {run}/5 completed")

        unique_count = len(set(outputs))

        print("Unique outputs:", unique_count, "/", RUNS)

    # Experiment B:
    # Compare top_p while keeping temperature fixed at 0.7
    top_p_values = [0.3, 0.95]

    print("\n" + "=" * 60)
    print("EXPERIMENT B: TOP-P COMPARISON")
    print("Fixed temperature = 0.7")
    print("=" * 60)

    for top_p in top_p_values:

        outputs = []

        print(f"\nTop-p: {top_p}")

        for run in range(1, RUNS + 1):

            try:
                result = call_ollama(
                    CREATIVE_PROMPT,
                    0.7,
                    top_p
                )

            except Exception as error:
                result = f"ERROR: {error}"

            outputs.append(result)

            all_results.append({
                "experiment": "top_p",
                "temperature": 0.7,
                "top_p": top_p,
                "run": run,
                "output": result
            })

            print(f"Run {run}/5 completed")

        unique_count = len(set(outputs))

        print("Unique outputs:", unique_count, "/", RUNS)

    # Save all generated outputs
    output_file = OUTPUT_DIR / "sampling_results.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            all_results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n" + "=" * 60)
    print("SAMPLING EXPERIMENT COMPLETED")
    print("=" * 60)

    print("Total generations:", len(all_results))
    print("Results saved:", output_file)


if __name__ == "__main__":
    main()
