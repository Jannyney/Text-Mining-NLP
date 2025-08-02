import nltk
import json
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.tag import pos_tag
from nltk import ne_chunk
from transformers import pipeline

# Ensure necessary downloads
nltk.download('punkt')
nltk.download('maxent_ne_chunker')
nltk.download('words')

# Load text
with open("book1.txt", "r", encoding="utf-8") as f:
    text = f.read()

# ---------------------- Entity Classification Using NLTK ----------------------

# Split text into sentences
sentences = sent_tokenize(text)

# Extract entities sentence by sentence
nltk_entities = []
for sentence in sentences:
    tokens = word_tokenize(sentence)
    pos_tags = pos_tag(tokens)
    ner_tree = ne_chunk(pos_tags)

    for subtree in ner_tree:
        if isinstance(subtree, nltk.Tree):
            entity_name = " ".join(word for word, tag in subtree.leaves())
            entity_type = subtree.label()
            nltk_entities.append({"entity": entity_name, "type": entity_type, "sentence": sentence})

# ---------------------- Entity Classification Using Hugging Face ----------------------

# Load Hugging Face NER pipeline
hf_pipeline = pipeline("ner", model="dbmdz/bert-large-cased-finetuned-conll03-english")

hf_entities = []
for sentence in sentences:
    hf_results = hf_pipeline(sentence)

    current_entity = {"entity": "", "type": "", "sentence": sentence}
    for entity in hf_results:
        word = entity["word"].replace("##", "")  # Merge subwords
        entity_type = entity["entity"].split("-")[-1]  # Remove B/I prefix

        if entity["entity"].startswith("B-") or not current_entity["entity"]:
            if current_entity["entity"]:  # Save previous entity
                hf_entities.append(current_entity)
            current_entity = {"entity": word, "type": entity_type, "sentence": sentence}
        else:
            current_entity["entity"] += " " + word

    if current_entity["entity"]:  # Save last entity
        hf_entities.append(current_entity)

# ---------------------- Save Results to JSON Files ----------------------
nltk_output_path = "../result/entityClassification/nltk_entity_classification.json"
hf_output_path = "../result/entityClassification/huggingface_entity_classification.json"

with open(nltk_output_path, "w", encoding="utf-8") as f:
    json.dump(nltk_entities, f, indent=4, ensure_ascii=False)

with open(hf_output_path, "w", encoding="utf-8") as f:
    json.dump(hf_entities, f, indent=4, ensure_ascii=False)

print(f"Entity classification completed.\nResults saved to:\n- {nltk_output_path}\n- {hf_output_path}")
