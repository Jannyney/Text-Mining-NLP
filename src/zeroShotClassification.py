from transformers import pipeline
import nltk
import json

# Download NLTK tokenizer (if not already downloaded)
nltk.download("punkt")

# Load the zero-shot classification model
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

# Define category labels
categories = ["politics", "sports", "technology", "entertainment", "science", "health", "economy"]

# Read text from book1.txt
with open("book1.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Split text into sentences
sentences = nltk.sent_tokenize(text)

# Perform zero-shot classification on each sentence
classified_sentences = []
for sentence in sentences:
    result = classifier(sentence, candidate_labels=categories)
    best_category = result["labels"][0]  # Select the highest confidence label
    
    classified_sentences.append({
        "sentence": sentence,
        "category": best_category
    })

# Save results to a JSON file
output_path = "../result/zeroShotClassification/zero_shot_sentences.json"
with open(output_path, "w", encoding="utf-8") as output_file:
    json.dump(classified_sentences, output_file, indent=4, ensure_ascii=False)

print(f"Zero-shot classification complete! Results saved to {output_path}")
