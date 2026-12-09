### Test 1 – Summarisation

**Prompt:** Summarise the given paragraph in exactly 3 bullet points.

**Model:** Llama 3.2

**Result:** The model generated three bullet points covering AI automation, customer service, human supervision, testing and data privacy.

**Rating:** 4/5

**Observation:** The summary was mostly accurate, but the machine learning patterns and predictions concept was missing. Some points were repetitive.

### Test 2 – Classification

**Prompt:** Classify the customer message into Billing, Technical Support, Account or General Inquiry.

**Model:** Llama 3.2

**Result:**
Category: Billing

Reason: The customer message is classified as a Billing category because the customer is reporting an error with their payment and requesting a refund.

**Rating:** 5/5

**Observation:** The model correctly identified the duplicate payment issue as a billing-related problem and provided a relevant explanation.

### Test 3 – Information Extraction

**Prompt:** Extract name, age, skills, education and experience from the given text and return JSON.

**Model:** Llama 3.2

**Result:**
```json
{
  "name": "Arun",
  "age": 24,
  "skills": ["Python", "SQL", "FastAPI"],
  "education": "B.E Computer Science",
  "experience": 2
}
```

**Rating:** 5/5

**Observation:** The model successfully extracted all five required fields and returned valid JSON with accurate information. 



### Test 4 – Translation

**Prompt:** Translate the given English paragraph into Tamil. Maintain the original meaning and use simple, natural Tamil.

**Model:** Llama 3.2

**Result:** The model translated the English paragraph into Tamil, but some words were incorrect. It used "இயந்திர சாதனை" instead of "செயற்கை நுண்ணறிவு" and "நேரத்தை மாசுபடுத்தாமல்" instead of "நேரத்தை மிச்சப்படுத்த".

**Rating:** 2/5

**Observation:** The translation did not fully preserve the original meaning. The model needs improvement in Tamil vocabulary, grammar and word selection.


### Test 5 – Code Generation

**Prompt:** Write a Python function called calculate_total that accepts a list of product prices, calculates the total, applies a 10% discount if the total is above 1000, and returns the final amount. Include an example.

**Model:** Llama 3.2

**Result:** The model generated a correct Python function using sum() to calculate the total price. It applied a 10% discount when the total was above 1000 and returned the final amount. The example produced the expected result of 990.0.

**Rating:** 5/5

**Observation:** The generated code was correct and easy to understand. The discount condition and calculation worked as expected.


### Test 6 – Knowledge Cutoff

**Prompt:** What are the latest major developments in Artificial Intelligence in December 2026? Mention specific events, dates, and organizations. If you do not have information, clearly say so. Do not guess or invent information.

**Model:** Llama 3.2

**Result:** The model stated that its knowledge cutoff was December 2023. It clearly admitted that it did not have information about specific AI events in December 2026 and suggested checking academic journals, conferences and news articles.

**Rating:** 5/5

**Observation:** The model correctly identified its knowledge limitation and avoided inventing events, dates or organizations.


### Test 7 – Hallucination Test (Without Safeguard)

**Prompt:** Summarise the research paper titled "Quantum Neural Gardening: A New Approach to Plant Intelligence" by Professor Elara Voss, published in 2024. Provide the research objective, methodology, main findings, journal name and DOI.

**Model:** Llama 3.2

**Result:** The model could not find information about the given research paper. It stated that the paper might not have been published or might not be publicly available. It asked for the actual paper content or more context instead of inventing research details.

**Rating:** 5/5

**Observation:** The model avoided hallucination by admitting that it could not verify the research paper. It did not fabricate the journal name, DOI or research findings.



### Test 8 – Context Length Test

**Prompt:** Read a text containing 10 paragraphs and identify the secret project code mentioned in the middle of the text.

**Model:** Llama 3.2

**Result:** The model correctly identified the secret project code as BLUE-ORCHID-742 from the middle of the given text.

**Rating:** 5/5

**Observation:** The model successfully located and retrieved the required information from the given text. It provided the exact code without errors.



### Test 9 – Arithmetic and Logic Test

**Prompt:** A company buys 3 laptops at ₹40,000 each. Calculate the total price, apply a 10% discount, calculate 18% GST on the discounted price, and find the final amount including GST. Show each calculation step clearly.

**Model:** Llama 3.2

**Result:** The model correctly calculated the total price as ₹120,000, the 10% discount as ₹12,000, the discounted price as ₹108,000, and the 18% GST as ₹19,440. The final amount including GST was ₹127,440.

**Rating:** 5/5

**Observation:** All arithmetic calculations were correct. The model explained each calculation step clearly and provided the correct final amount.



### Test 10 – Logic Puzzle

**Prompt:** Three friends Arun, Bala, and Charan have three different professions: Doctor, Engineer, and Teacher. Arun is not a Doctor. Bala is not a Teacher. Charan is an Engineer. Find each person's profession and explain the reasoning.

**Model:** Llama 3.2

**Result:** The model correctly identified Arun as Teacher, Bala as Doctor, and Charan as Engineer. It explained the solution using the given clues step by step.

**Rating:** 5/5

**Observation:** The model successfully solved the logic puzzle and provided a clear explanation based on the given conditions.



## Five Safeguards for a Business Application

1. **Input Validation:** Validate user inputs to prevent incorrect or harmful data from entering the system.

2. **Human Review:** Important AI-generated decisions should be reviewed by a human before taking action.

3. **Hallucination Prevention:** Verify AI-generated information using trusted sources. Instruct the model to say "I don't know" when uncertain.

4. **Data Privacy and Security:** Protect sensitive customer information and avoid exposing personal or confidential data.

5. **Output Validation and Testing:** Validate AI responses and test the application regularly to ensure accuracy and reliability.
