
# Prompt Engineering Toolkit

## 1. Project Overview

This project demonstrates prompt engineering techniques using
the Ollama local LLM (Llama 3.2).

The toolkit explores classification prompts, structured prompts,
few-shot examples, step-by-step problem solving, sampling
parameters and structured JSON extraction.

## 2. Technologies Used

- Python
- Ollama
- Llama 3.2
- Requests
- Pydantic
- JSON
- CSV

## 3. Project Structure

```text
task4_prompt_engineering_toolkit/
│
├── data/
│   ├── golden_tickets.json
│   └── resume_paragraphs.json
│
├── prompts/
│   ├── classification_v1.txt
│   ├── classification_v2.txt
│   ├── classification_v3.txt
│   └── bad_prompts_improved.txt
│
├── experiments/
│   ├── classification.py
│   ├── chain_of_thought.py
│   ├── sampling_experiment.py
│   └── resume_extraction.py
│
├── schemas/
│   └── resume_schema.py
│
├── outputs/
│   ├── classification_results.json
│   ├── classification_results.csv
│   ├── chain_of_thought_results.json
│   ├── sampling_results.json
│   └── resume_extraction_results.json
│
└── README.md
```

## 4. Setup Instructions

### Step 1: Install Python dependencies

```bash
python -m pip install requests pydantic
```

### Step 2: Install and start Ollama

Download Ollama from:

https://ollama.com/

Pull the model:

```bash
ollama pull llama3.2
```

### Step 3: Verify the model

```bash
ollama list
```

The model used in this project is:

`llama3.2:latest`

### Step 4: Verify Ollama API

```bash
python -c "import requests; print(requests.get('http://localhost:11434/api/tags').status_code)"
```

Expected status:

`200`

## 5. Experiments

### Experiment 1: Classification Prompt Comparison

Created a golden dataset containing 15 customer support tickets.

Categories:
- Billing
- Technical
- Account

Priority levels:
- Low
- Medium
- High

Three prompt versions were tested at temperature 0.

| Prompt | Correct | Overall Accuracy |
|---|---:|---:|
| V1 - Basic | 7/15 | 46.67% |
| V2 - Structured | 11/15 | 73.33% |
| V3 - Few-shot | 10/15 | 66.67% |

Observation:

The structured prompt (V2) achieved the highest overall
accuracy of 73.33%. The few-shot prompt achieved 100%
category accuracy but lower priority accuracy.

### Experiment 2: Step-by-Step Problem Solving

Five mathematical word problems were tested using two methods.

| Method | Correct Answers | Accuracy |
|---|---:|---:|
| Without step-by-step | 5/5 | 100% |
| With step-by-step | 5/5 | 100% |

Observation:

Both methods achieved 100% final-answer accuracy.
The step-by-step prompt also provided concise calculations
to make the answers easier to understand.

### Experiment 3: Sampling Parameters

A creative story prompt was tested with different
temperature and top-p settings.

Temperature comparison (top-p = 0.95):

| Temperature | Unique Outputs |
|---|---:|
| 0 | 2/5 |
| 0.7 | 5/5 |
| 1.2 | 5/5 |

Top-p comparison (temperature = 0.7):

| Top-p | Unique Outputs |
|---|---:|
| 0.3 | 5/5 |
| 0.95 | 5/5 |

Observation:

Temperature 0 produced fewer unique outputs.
Higher temperatures produced more variation in this test.

Both top-p settings produced five unique outputs.
Uniqueness alone does not determine story quality.

### Experiment 4: Structured Resume Extraction

Five resume paragraphs were tested with and without
Ollama JSON mode.

Pydantic was used to validate the extracted data.

Required fields:
- name
- skills
- years_experience

Results:

| Method | Valid | Invalid |
|---|---:|---:|
| Without JSON mode | 4/5 | 1 |
| With JSON mode | 5/5 | 0 |

Observation:

JSON mode achieved 100% valid outputs in this experiment.
Pydantic validation helped ensure the output followed
the required data structure.

### Experiment 5: Bad Prompt Improvement

Three unclear prompts were rewritten:

1. Customer ticket classification
2. Resume information extraction
3. Creative story generation

Improvements included:
- Defining the role and task.
- Providing clear instructions.
- Specifying output formats.
- Adding constraints.
- Providing examples where useful.

The improved prompts reduce ambiguity and make
the expected response structure clearer.

## 6. Important Concepts

### System Prompts
Define the model's role, behaviour and task instructions.

### Zero-shot Prompting
Ask the model to perform a task without providing examples.

### Few-shot Prompting
Provide examples to guide the model's response.

### Chain-of-Thought Style Prompting
Request concise calculation steps and a final answer.

### Temperature
Controls the randomness of generated responses.

### Top-p
Controls token selection using cumulative probability.

### Structured Output
Requests data in a defined format such as JSON.

### Pydantic Validation
Checks whether extracted data matches the required schema.

## 7. How to Run the Experiments

Run these commands from the project root directory:

```bash
python experiments/classification.py
```

```bash
python experiments/chain_of_thought.py
```

```bash
python experiments/sampling_experiment.py
```

```bash
python experiments/resume_extraction.py
```

The generated results are saved in the `outputs/` folder.

## 8. Limitations

- Results depend on the selected LLM and its model version.
- The golden dataset contains only 15 tickets.
- Resume extraction quality depends on the input text.
- JSON mode ensures structured formatting but does not guarantee factual correctness.
- Sampling uniqueness does not necessarily mean better creativity.
- Accuracy measured on this small dataset may not generalize
  to real-world customer support tickets.

## 9. Conclusion

This project demonstrates how prompt structure affects
LLM responses.

The experiments showed that structured prompts improved
classification accuracy compared with the basic prompt.

JSON mode improved the reliability of resume extraction,
and sampling parameters influenced output variation.

Pydantic validation provided an additional layer of
reliability for structured data.

Overall, clear instructions, appropriate examples,
structured output and validation are important techniques
for building reliable LLM applications.
