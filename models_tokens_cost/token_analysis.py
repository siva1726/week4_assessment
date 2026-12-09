
import tiktoken

# Load tokenizer
encoding = tiktoken.get_encoding("cl100k_base")

# Five sample texts
sentence = "Artificial intelligence is changing the way people work."

paragraph = """
Machine learning is a part of artificial intelligence.
It allows computers to learn from data and make predictions.
Python is widely used for machine learning because it is simple
and provides many useful libraries.
"""

page = """
Artificial intelligence is an important technology in the modern world.
It is used in healthcare, education, banking, business and transportation.
Machine learning helps computers identify patterns from data and make
useful predictions. Deep learning is a subset of machine learning that
uses neural networks to solve complex problems. Natural language
processing helps computers understand and generate human language.
Python is one of the most popular programming languages for AI development.
It provides libraries such as NumPy, Pandas, Scikit-learn and TensorFlow.
Businesses use AI systems to automate repetitive tasks, improve customer
service and support decision making. However, AI systems can sometimes
produce incorrect results. Therefore, human review, testing and responsible
development are important when building AI applications.
""" * 20

json_text = """
{
    "name": "Siva",
    "role": "AI ML Workflow Engineer",
    "skills": ["Python", "Machine Learning", "FastAPI"],
    "experience": 0
}
"""

tamil_sentence = "செயற்கை நுண்ணறிவு தொழில்நுட்பம் உலகத்தை மாற்றுகிறது."

# Store texts
texts = {
    "Sentence": sentence,
    "Paragraph": paragraph,
    "Page": page,
    "JSON": json_text,
    "Tamil Sentence": tamil_sentence
}

print("\nTOKEN ANALYSIS REPORT")
print("-" * 50)

for name, text in texts.items():

    tokens = encoding.encode(text)

    word_count = len(text.split())
    token_count = len(tokens)

    words_per_token = word_count / token_count

    fits_8k = token_count <= 8000
    fits_128k = token_count <= 128000

    print("\nText Type:", name)
    print("Words:", word_count)
    print("Tokens:", token_count)
    print("Words per Token:", round(words_per_token, 3))
    print("Fits 8K:", fits_8k)
    print("Fits 128K:", fits_128k)

print("\nToken analysis completed successfully!")
