import nltk
import json
from nltk.tokenize import sent_tokenize
from nltk.sentiment import SentimentIntensityAnalyzer
from transformers import pipeline

# Ensure necessary downloads
nltk.download('vader_lexicon')
nltk.download('punkt')

# Load text from book1.txt
with open("book1.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Split text into sentences
sentences = sent_tokenize(text)

# ---------------------- Sentiment Analysis Using NLTK ----------------------
sia = SentimentIntensityAnalyzer()

nltk_results = []
for i, sentence in enumerate(sentences):
    sentiment_scores = sia.polarity_scores(sentence)
    nltk_results.append({
        "sentence_id": i+1,
        "sentence": sentence,
        "sentiment_scores": sentiment_scores
    })

# ---------------------- Sentiment Analysis Using Hugging Face ----------------------
hf_pipeline = pipeline("sentiment-analysis")

hf_results = []
for i, sentence in enumerate(sentences):
    result = hf_pipeline(sentence)[0]
    sentiment = result['label']
    score = result['score']
    
    # Convert Hugging Face result to match NLTK output format
    if sentiment == 'POSITIVE':
        hf_sentiment = {'neg': 0.0, 'neu': 1 - score, 'pos': score, 'compound': score}
    else:
        hf_sentiment = {'neg': score, 'neu': 1 - score, 'pos': 0.0, 'compound': -score}
    
    hf_results.append({
        "sentence_id": i+1,
        "sentence": sentence,
        "sentiment_scores": hf_sentiment
    })

# ---------------------- Save Results to JSON Files ----------------------
# Define file paths
nltk_output_path = "../result/sentimentalAnalysis/nltk_sentiment_results.json"
hf_output_path = "../result/sentimentalAnalysis/huggingface_sentiment_results.json"

# Save NLTK results
with open(nltk_output_path, "w", encoding="utf-8") as f:
    json.dump(nltk_results, f, indent=4, ensure_ascii=False)

# Save Hugging Face results
with open(hf_output_path, "w", encoding="utf-8") as f:
    json.dump(hf_results, f, indent=4, ensure_ascii=False)

print(f"Sentiment analysis completed.\nResults saved to:\n- {nltk_output_path}\n- {hf_output_path}")
