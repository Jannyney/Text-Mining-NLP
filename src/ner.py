import nltk
import json
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk import pos_tag, ne_chunk
from transformers import pipeline

# Ensure necessary downloads
nltk.download('punkt')
nltk.download('maxent_ne_chunker')
nltk.download('words')

# Load text
with open("book1.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Split text into sentences
sentences = sent_tokenize(text)

# ---------------------- NER Using NLTK ----------------------
nltk_ner_results = []
for i, sentence in enumerate(sentences):
    tokens = word_tokenize(sentence)
    pos_tags = pos_tag(tokens)
    ner_tree = ne_chunk(pos_tags)

    entities = []
    for subtree in ner_tree:
        if hasattr(subtree, 'label'):
            entity_name = " ".join([token for token, pos in subtree])
            entity_type = subtree.label()
            entities.append({"entity": entity_name, "type": entity_type})

    nltk_ner_results.append({"sentence": sentence, "entities": entities})

# ---------------------- NER Using Hugging Face ----------------------
ner_pipeline = pipeline("ner", model="dbmdz/bert-large-cased-finetuned-conll03-english")

hf_ner_results = []
for i, sentence in enumerate(sentences):
    hf_results = ner_pipeline(sentence)

    merged_entities = []
    current_entity = {"entity": "", "type": ""}

    for entity in hf_results:
        word = entity["word"].replace("##", "")  # Merge split words
        entity_type = entity["entity"].split("-")[-1]  # Extract entity type (remove B/I prefix)

        if entity["entity"].startswith("B-") or not current_entity["entity"]:  # New entity starts
            if current_entity["entity"]:  # Save previous entity
                merged_entities.append(current_entity)
            current_entity = {"entity": word, "type": entity_type}
        else:  # Continuing the same entity
            current_entity["entity"] += " " + word

    if current_entity["entity"]:  # Save last entity
        merged_entities.append(current_entity)

    hf_ner_results.append({"sentence": sentence, "entities": merged_entities})

# ---------------------- Save Results to JSON Files ----------------------
nltk_output_path = "../result/ner/nltk_ner_results.json"
hf_output_path = "../result/ner/huggingface_ner_results.json"

with open(nltk_output_path, "w", encoding="utf-8") as f:
    json.dump(nltk_ner_results, f, indent=4, ensure_ascii=False)

with open(hf_output_path, "w", encoding="utf-8") as f:
    json.dump(hf_ner_results, f, indent=4, ensure_ascii=False)

print(f"Named Entity Recognition (NER) completed.\nResults saved to:\n- {nltk_output_path}\n- {hf_output_path}")
