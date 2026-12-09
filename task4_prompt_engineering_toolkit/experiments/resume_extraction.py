
import json
import re
from pathlib import Path

import requests
from pydantic import BaseModel, Field, ValidationError


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "resume_paragraphs.json"
OUTPUT_DIR = BASE_DIR / "outputs"

API_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:latest"


# Pydantic schema
class ResumeData(BaseModel):
    name: str = Field(min_length=1)
    skills: list[str] = Field(min_length=1)
    years_experience: int = Field(ge=0, le=50)


def call_ollama(prompt, json_mode=False):

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0,
            "num_predict": 300
        }
    }

    # Enable Ollama JSON mode
    if json_mode:
        payload["format"] = "json"

    response = requests.post(
        API_URL,
        json=payload,
        timeout=300
    )

    response.raise_for_status()

    return response.json()["response"].strip()


def extract_json(text):

    # Try parsing the complete response
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Try extracting a JSON object from extra text
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        return json.loads(match.group())

    raise ValueError("No valid JSON object found")


def main():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        resumes = json.load(file)

    if not resumes:
        print("No resume paragraphs found.")
        return

    all_results = []

    modes = [
        ("without_json_mode", False),
        ("with_json_mode", True)
    ]

    for mode_name, json_mode in modes:

        print("\n" + "=" * 60)
        print("EXPERIMENT:", mode_name)
        print("=" * 60)

        valid_count = 0
        invalid_count = 0

        for index, resume in enumerate(resumes, start=1):

            prompt = f"""
You are an expert resume information extractor.

Extract the following fields from the resume paragraph:
- name: candidate's full name
- skills: list of technical and professional skills
- years_experience: total years of work experience as an integer

Rules:
- Use only information present in the resume.
- Do not invent missing information.
- If the candidate is a fresher, use 0 years.
- Return only a JSON object.
- Do not include Markdown or explanations.

Required JSON format:
{{
    "name": "Candidate Name",
    "skills": ["Skill 1", "Skill 2"],
    "years_experience": 0
}}

Resume:
{resume["resume"]}
"""

            raw_output = ""
            parsed_data = None
            validation_error = None

            try:

                raw_output = call_ollama(
                    prompt,
                    json_mode=json_mode
                )

                parsed_data = extract_json(raw_output)

                # Validate using Pydantic
                validated_data = ResumeData.model_validate(
                    parsed_data
                )

                valid_count += 1

                validated_result = validated_data.model_dump()

                print(
                    f"Resume {index}/5: VALID | "
                    f"Name: {validated_data.name} | "
                    f"Skills: {len(validated_data.skills)} | "
                    f"Experience: {validated_data.years_experience}"
                )

            except (
                requests.RequestException,
                json.JSONDecodeError,
                ValueError,
                ValidationError,
                TypeError
            ) as error:

                invalid_count += 1
                validation_error = str(error)
                validated_result = None

                print(
                    f"Resume {index}/5: INVALID | "
                    f"Reason: {validation_error}"
                )

            all_results.append({
                "mode": mode_name,
                "resume_id": resume["id"],
                "valid": validated_result is not None,
                "extracted_data": validated_result,
                "raw_output": raw_output,
                "error": validation_error
            })

        print("\nSummary for", mode_name)
        print("Total resumes:", len(resumes))
        print("Valid outputs:", valid_count)
        print("Invalid outputs:", invalid_count)

    # Save results
    output_file = OUTPUT_DIR / "resume_extraction_results.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            all_results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n" + "=" * 60)
    print("RESUME EXTRACTION EXPERIMENT COMPLETED")
    print("=" * 60)
    print("Total extraction attempts:", len(all_results))
    print("Results saved:", output_file)


if __name__ == "__main__":
    main()
