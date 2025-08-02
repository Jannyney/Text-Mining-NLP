import json
import wikipediaapi
from nltk.tokenize import word_tokenize
from nltk import pos_tag

# Initialize Wikipedia API with user agent
wiki_wiki = wikipediaapi.Wikipedia(
    language='en',
    user_agent="CustomEntityClassifier/1.0 (contact: your_email@example.com)"
)

def get_wikipedia_first_sentence(entity_name):
    """Retrieve the first sentence from the Wikipedia summary of an entity."""
    page = wiki_wiki.page(entity_name)
    
    if not page.exists():
        return None  # Entity not found in Wikipedia
    
    summary = page.summary
    first_sentence = summary.split(". ")[0] + "."  # Extract first sentence
    return first_sentence

def extract_noun_phrase(sentence):
    """Extract the first noun phrase from a sentence as the entity category."""
    if not sentence:
        return "Thing"  # Default category for unknown entities

    words = word_tokenize(sentence)
    pos_tags = pos_tag(words)

    # Find the first noun phrase (NN, NNS, NNP)
    for word, tag in pos_tags:
        if tag.startswith("NN"):
            return word
    
    return "Thing"  # If no noun is found, assign "Thing"

# ---------------------- Load NER Results ----------------------
nltk_ner_path = "../result/ner/nltk_ner_results.json"
hf_ner_path = "../result/ner/huggingface_ner_results.json"

with open(nltk_ner_path, "r", encoding="utf-8") as f:
    nltk_ner_data = json.load(f)

with open(hf_ner_path, "r", encoding="utf-8") as f:
    hf_ner_data = json.load(f)

# Extract unique entities from both NER results
nltk_entities = {entity["entity"]: entity["type"] for sentence in nltk_ner_data for entity in sentence["entities"]}
hf_entities = {entity["entity"]: entity["type"] for sentence in hf_ner_data for entity in sentence["entities"]}

# ---------------------- Wikipedia Lookup & Category Extraction ----------------------
custom_entities = {}

for entity in set(nltk_entities.keys()).union(set(hf_entities.keys())):
    first_sentence = get_wikipedia_first_sentence(entity)
    category = extract_noun_phrase(first_sentence)
    
    custom_entities[entity] = {
        "first_sentence": first_sentence if first_sentence else "No Wikipedia entry found.",
        "category": category
    }

# ---------------------- Save Results ----------------------
output_path = "../result/customEntityClassification/custom_entity_classification.json"
output_data = {
    "nltk_entities": nltk_entities,
    "huggingface_entities": hf_entities,
    "custom_entity_classification": custom_entities
}

with open(output_path, "w", encoding="utf-8") as f:
    json.dump(output_data, f, indent=4, ensure_ascii=False)

print(f"Custom entity classification completed! Results saved to {output_path}")
