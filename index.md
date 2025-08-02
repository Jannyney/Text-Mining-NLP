HW 2 Text Mining/NLP
===============
by Tawanrat Piriyalertsak

# Description of the Data Used for Processing 

The dataset used for processing consists of **689 sentences** of the first chapter   _The Keys of the Chest_ from the book A Creel of Irish Stories by Jane Barlow. It includes vivid descriptions of the secluded valley of Letterglas, historical elements, and a mysterious stone linked to hidden treasures. The text follows Eileen Fitzmaurice’s story, exploring themes of loss, family legacy, and mystery. The file is stored in ./src/book1.txt

Title: A creel of Irish stories

Author: Jane Barlow

Release date: March 11, 2025 [eBook #75587]

Language: English

Original publication: London: Methuen & Co, 1897


# Subtask and Main Results 

## Sentiment Analysis

### NLTK
- **Sentence**: 
  "THE KEYS OF THE CHEST  
  The little valley of Letterglas is a very green and very lonesome place almost always, for snow seldom lies on it, and the few people who come into it depart again even sooner and as tracelessly, so that its much grass spreads from month to month uncovered and untrodden."

- **Sentiment Scores**:
  - Negative: 0.05
  - Neutral: 0.909
  - Positive: 0.042
  - Compound: -0.1182

### Hugging Face
- **Sentence**: 
  "THE KEYS OF THE CHEST  
  The little valley of Letterglas is a very green and very lonesome place almost always, for snow seldom lies on it, and the few people who come into it depart again even sooner and as tracelessly, so that its much grass spreads from month to month uncovered and untrodden."

- **Sentiment Scores**:
  - Negative: 0.9568
  - Neutral: 0.0432
  - Positive: 0.0
  - Compound: -0.9568


## Named Entity Recognition

### NLTK
- **Sentence**: 
  "THE KEYS OF THE CHEST  
  The little valley of Letterglas is a very green and very lonesome place almost always, for snow seldom lies on it, and the few people who come into it depart again even sooner and as tracelessly, so that its much grass spreads from month to month uncovered and untrodden."
  
- **Entities**:
  - "KEYS OF" - Organization
  - "THE" - Organization
  - "Letterglas" - GPE (Geopolitical Entity)

- **Sentence**: 
  "It runs westward—that is, towards the ocean—but never reaches the shore, because a great grassy curtain intervenes, curved round the end of it, and prolonged in the lower hill-ranges that bound it to north and south."
  
- **Entities**: None

### Hugging Face
- **Sentence**: 
  "THE KEYS OF THE CHEST  
  The little valley of Letterglas is a very green and very lonesome place almost always, for snow seldom lies on it, and the few people who come into it depart again even sooner and as tracelessly, so that its much grass spreads from month to month uncovered and untrodden."
  
- **Entities**:
  - "Letter g las" - LOC (Location)

- **Sentence**: 
  "It runs westward—that is, towards the ocean—but never reaches the shore, because a great grassy curtain intervenes, curved round the end of it, and prolonged in the lower hill-ranges that bound it to north and south."
  
- **Entities**: None


## Entity Classification

### NLTK
- **Entity**: "KEYS OF"  
  - Type: Organization
  - Sentence: "THE KEYS OF THE CHEST  
    The little valley of Letterglas is a very green and very lonesome place almost always, for snow seldom lies on it, and the few people who come into it depart again even sooner and as tracelessly, so that its much grass spreads from month to month uncovered and untrodden."

- **Entity**: "THE"  
  - Type: Organization
  - Sentence: "THE KEYS OF THE CHEST  
    The little valley of Letterglas is a very green and very lonesome place almost always, for snow seldom lies on it, and the few people who come into it depart again even sooner and as tracelessly, so that its much grass spreads from month to month uncovered and untrodden."

### Hugging Face
- **Entity**: "Letter g las"  
  - Type: LOC (Location)
  - Sentence: "THE KEYS OF THE CHEST  
    The little valley of Letterglas is a very green and very lonesome place almost always, for snow seldom lies on it, and the few people who come into it depart again even sooner and as tracelessly, so that its much grass spreads from month to month uncovered and untrodden."

- **Entity**: "Gothic"  
  - Type: MISC (Miscellaneous)
  - Sentence: "Only at one point—about midway on the right hand looking westward—it is suddenly broken by a sharp dip down and up again, making a gap like an inverted Gothic arch."


## Custom Entity Classification

### Failure
- **First Sentence**: "Failure is the social concept of not meeting a desirable or intended objective, and is usually viewed as the opposite of success."
- **Category**: Failure

### Paddy Murray
- **First Sentence**: "Patrick Murray may refer to: Patrick Murray (actor) (born 1956), English screen actor... (list continues)"
- **Category**: Patrick

### S lie ve A rd g re ine Eileen
- **First Sentence**: "No Wikipedia entry found."
- **Category**: Thing

### Glendoula House
- **First Sentence**: "No Wikipedia entry found."
- **Category**: Thing

### Silver
- **First Sentence**: "Silver is a chemical element; it has symbol Ag (from Latin argentum 'silver', derived from Proto-Indo-European *h₂erǵ 'shiny, white') and atomic number 47."
- **Category**: Silver


## Zero-Shot Classification

The categories for this classification are "politics", "sports", "technology", "entertainment", "science", "health", "economy"

- **Sentence**: "THE KEYS OF THE CHEST  
  The little valley of Letterglas is a very green and very lonesome place almost always, for snow seldom lies on it, and the few people who come into it depart again even sooner and as tracelessly, so that its much grass spreads from month to month uncovered and untrodden."
  - **Category**: Economy

- **Sentence**: "It runs westward—that is, towards the ocean—but never reaches the shore, because a great grassy curtain intervenes, curved round the end of it, and prolonged in the lower hill-ranges that bound it to north and south."
  - **Category**: Economy

- **Sentence**: "They are just swarded embankments of most simple construction, with scarcely a fold to complicate the sweep of their smooth green slopes, and the outline of their ridge against the sky undulates as softly as young corn in a drowsy breeze."
  - **Category**: Economy



# Comparison of Methods for Sentiment Analysis, NER, Entity Classification, and Custom Entity Classification

## 1. Sentiment Analysis

| **Method**             | **NLTK (TextBlob)**                              | **Language Model (Hugging Face)**                      | **Explanation**                                                                                                                                      |
|------------------------|-------------------------------------------------|-------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Approach**            | Rule-based, lexicon-based                       | Transformer-based deep learning models                | NLTK (TextBlob) uses a rule-based approach, relying on pre-defined lexicons and a simple polarity score, whereas language models like Hugging Face use deep learning to understand context and nuances in sentiment. |
| **Strengths**           | Simple, fast, good for basic tasks              | More nuanced understanding of context and emotions    | NLTK is quick for basic sentiment tasks and simple texts but may fail in nuanced emotional analysis, whereas language models capture more complex sentiments and context.   |
| **Weaknesses**          | Limited context understanding, less accurate    | Computationally heavier, requires more resources      | NLTK may miss subtle emotional cues and struggle with sarcasm or mixed emotions. Hugging Face models can be resource-intensive and slower to execute.         |
| **Example Reference**   | Example where NLTK gives a neutral sentiment    | Example where Hugging Face detects a strong negative sentiment | In the given example, **Hugging Face** was able to recognize the stronger negative sentiment in the text about a lonely valley, while **NLTK** was more neutral.   |

---

## 2. Named Entity Recognition (NER)

| **Method**             | **NLTK (spaCy)**                                   | **Language Model (Hugging Face)**                        | **Explanation**                                                                                                                                             |
|------------------------|--------------------------------------------------|---------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Approach**            | Pattern-based, rule-based, pre-trained models    | Deep learning with transformer models (BERT, GPT, etc.)  | **NLTK (spaCy)** uses rule-based or statistical models, identifying entities based on linguistic patterns, while **Hugging Face** uses deep learning for more sophisticated and context-aware NER. |
| **Strengths**           | Lightweight, fast, and easy to integrate         | Highly accurate, context-sensitive, capable of handling complex entities    | **NLTK** is faster and simpler for basic named entity recognition. **Hugging Face** excels at recognizing a wide variety of entities, including less common or context-specific ones. |
| **Weaknesses**          | Struggles with ambiguous or complex entities     | May still make errors, especially with entities in complex or non-standard text | **NLTK** can misclassify common words as entities (like 'the' or 'keys of') and may struggle with nuanced contexts. **Hugging Face** is more robust but may still misclassify due to typographical errors. |
| **Example Reference**   | NLTK misclassifying "KEYS OF" as an Organization  | Hugging Face identifying "Letterglas" as a location | In the example, **NLTK** misclassified common words as organizations, while **Hugging Face** recognized "Letterglas" as a location but made a typo. |

---

## 3. Entity Classification

| **Method**             | **NLTK (spaCy)**                                   | **Language Model (Hugging Face)**                        | **Explanation**                                                                                                                                             |
|------------------------|--------------------------------------------------|---------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Approach**            | Pre-trained entity classifiers, rule-based       | Pre-trained transformer models, context-aware           | **NLTK** uses rule-based systems or statistical classifiers to label entities, while **Hugging Face** utilizes deep learning models that understand the context better. |
| **Strengths**           | Fast and good for well-defined, clear entities   | Better at identifying and categorizing complex entities in context | **Hugging Face** performs well when recognizing complex, multi-word entities or contextual variations. **NLTK** works well for simpler and more defined entities. |
| **Weaknesses**          | Limited to predefined categories, rigid          | Resource-intensive, can struggle with obscure entities                  | **NLTK** might struggle with obscure or newly coined entities. **Hugging Face** could miss entities in domain-specific texts or small contexts, though it excels in general use. |
| **Example Reference**   | NLTK misclassifying ‘THE’ as an organization     | Hugging Face classifying ‘Gothic’ as Miscellaneous       | In the example, **NLTK** misclassified ‘THE’ as an organization, while **Hugging Face** recognized 'Gothic' as a miscellaneous entity. **Hugging Face** could categorize more diverse types. |

---

## 4. Custom Entity Classification with Wikipedia vs. Previous NER Classifications

| **Method**             | **Wikipedia Classification**                        | **NER Classification (NLTK / Hugging Face)**                   | **Explanation**                                                                                                                                             |
|------------------------|-----------------------------------------------------|----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Approach**            | Custom, based on Wikipedia’s structured knowledge   | Based on pre-trained models focused on standard entities      | Custom entity classification, such as using Wikipedia data, allows for detailed, descriptive classifications, while NER is focused on recognizing entities from the text. |
| **Strengths**           | Offers deep, rich entity definitions from an encyclopedic source | Fast and effective for standard text and common entities      | Wikipedia classification adds depth to entity understanding and captures broader categories, while **NER** models excel at quickly tagging entities in raw text.  |
| **Weaknesses**          | Requires additional processing and data retrieval   | May overlook nuanced, less standard entities                  | Wikipedia-based classification can be time-consuming and less responsive in real-time tasks. NER may miss more obscure or specialized entities. |
| **Example Reference**   | ‘Failure’, ‘Paddy Murray’, ‘Silver’ defined in Wikipedia | NER models missed ‘Paddy Murray’, ‘Silver’                    | In the example, **Wikipedia** provided detailed classifications for terms like 'Failure' and 'Paddy Murray', whereas **NER** models did not recognize these terms as key entities in the text. |

---

## Summary of Key Differences

1. **Sentiment Analysis**:
   - **NLTK** is great for simple tasks and quick results but lacks context-awareness. **Hugging Face** models provide more nuanced results by understanding the context, sarcasm, and emotions behind the text.

2. **Named Entity Recognition (NER)**:
   - **NLTK (spaCy)** is fast and works well for clear, predefined entities but may misclassify or miss nuanced entities.
   - **Hugging Face** uses transformer models that understand context, offering more accurate and detailed entity recognition, but might be slower and require more resources.

3. **Entity Classification**:
   - **NLTK (spaCy)** is good for simple entity classification tasks but can struggle with complex or ambiguous entities.
   - **Hugging Face** excels at classifying complex entities in context and recognizes a broader range of entity types.

4. **Custom Entity Classification with Wikipedia**:
   - **Wikipedia-based custom classification** is beneficial for adding richness to entity descriptions, especially for terms not recognized by standard NER models. However, it requires additional processing and isn't always real-time.
   - **NER models** are useful for extracting common entities in real-time from raw text but may miss more obscure or specialized entities that would be captured in Wikipedia-based classifications.

In general, **Hugging Face** models excel at understanding context and working with complex data, making them more accurate for most tasks, while **NLTK** (spaCy) is better for simpler, faster tasks with fewer computational demands. Custom Wikipedia-based classification adds a valuable layer of entity knowledge but requires more effort and data processing.


# Implementation Overview

## 1. Sentiment Analysis

Sentiment analysis is the process of determining the emotional tone behind a series of words, often used to understand the attitudes, opinions, and emotions expressed within an online mention. 

### Issues During Design/Implementation:
- **Context Limitations**: Basic sentiment analysis models (like those in NLTK or TextBlob) often struggle with understanding sarcasm, mixed emotions, and subtle nuances in text. They typically classify text as positive, negative, or neutral without considering deeper context.
- **Simple Classification**: These models classify sentiment into broad categories, but they may not capture complex emotions such as anger, joy, or sadness effectively.

### Ideas for Extensions/Improvements:
- **Transformer-based Models**: Moving towards transformer-based models like BERT or RoBERTa could improve accuracy, as these models understand the context of the words better.
- **Fine-Grained Sentiment**: Adding emotion detection to improve the granularity of sentiment analysis beyond basic positive/negative/neutral categories.
- **Multi-Language Support**: Expanding sentiment analysis to handle multiple languages and dialects would be a valuable enhancement, especially for global applications.

---

## 2. Named Entity Recognition (NER)

NER refers to the process of identifying and classifying entities (such as names of people, organizations, locations, etc.) in text.

### Issues During Design/Implementation:
- **Entity Scope**: Pre-trained models like spaCy can effectively detect common entities, but they often struggle with less common or domain-specific entities. For example, it might misclassify a term like "Apple" when it’s used in different contexts (company vs fruit).
- **Accuracy in Complex Contexts**: Ambiguities in language, such as multiple entities sharing the same name or phrases with mixed meanings, can confuse the model, resulting in inaccurate classifications.

### Ideas for Extensions/Improvements:
- **Domain-Specific Models**: Developing domain-specific NER models by training them on custom datasets for industries like medicine or law can significantly improve entity recognition in these fields.
- **Multilingual NER**: Expanding the scope of NER models to work with multiple languages would enhance their utility in global applications.
- **Custom Entity Types**: Users could train their own models to detect niche or emerging entity types that are not part of the general NER system.

---

## 3. Entity Classification

Entity classification refers to categorizing entities into predefined types (such as people, organizations, locations, etc.).

### Issues During Design/Implementation:
- **Static Classification**: Using a dictionary or rule-based approach for entity classification can become outdated as new entities or categories emerge. It requires continuous manual updates to keep the classification system accurate.
- **Scalability**: This method does not scale well when new, unknown entities appear, leading to misclassification if entities are not present in the predefined list.

### Ideas for Extensions/Improvements:
- **Machine Learning-Based Classification**: A more scalable solution would be training a machine learning model on labeled data that can classify unseen entities dynamically.
- **Real-Time Updates**: By integrating external sources like Wikipedia, it would be possible to update the entity list automatically as new information becomes available, improving classification accuracy.
- **Fine-Tuning with Context**: Using more sophisticated models like transformers (BERT, GPT) for entity classification could improve accuracy, as these models can classify entities based on context rather than static predefined categories.

---

## 4. Custom Entity Classification with Wikipedia

Using Wikipedia for custom entity classification involves querying the Wikipedia API to retrieve a page's summary and classifying the entity based on its description.

### Issues During Design/Implementation:
- **Disambiguation**: Wikipedia pages often contain multiple meanings for an entity (e.g., "Apple" could refer to a company or a fruit). Handling such ambiguities is a challenge and requires additional logic for disambiguation.
- **Entity Coverage**: Not all entities have sufficiently detailed Wikipedia pages, which could affect classification accuracy. Additionally, some newly coined terms or niche entities may not have entries yet.

### Ideas for Extensions/Improvements:
- **Advanced Disambiguation**: Improving disambiguation by querying multiple sources or using entity linking techniques to resolve ambiguities effectively.
- **Real-Time Classification**: Leveraging live Wikipedia data to classify new and emerging entities in real time, using more advanced entity recognition and linking techniques.
- **Additional Sources**: Combining Wikipedia data with other knowledge bases (e.g., Wikidata, Freebase) could help improve classification accuracy and handle a wider range of entities.

---

## Issues During Design/Implementation

- **Limited Scope**: All methods discussed (sentiment analysis, NER, entity classification) depend heavily on the quality and scope of the training data. The effectiveness of these models diminishes when faced with uncommon or unseen data.
- **Complexity in Language**: Human language is inherently ambiguous and context-dependent. Sentiment, entities, and classification types often vary based on nuances in tone, context, or domain, which can result in misinterpretations by simpler models.
- **Computational Overhead**: More advanced models, such as transformers, although providing better performance, require more computational resources and may not be feasible for real-time or low-resource environments.

---

## Ideas for Extensions/Improvements/Future Work

- **Transfer Learning**: One potential extension is the use of transfer learning with pre-trained models like BERT or GPT, which can be fine-tuned on specific datasets to improve performance in specialized tasks, such as domain-specific sentiment analysis or NER.
- **Real-Time Updates**: Introducing real-time entity classification by integrating external data sources, such as Wikipedia or news feeds, could ensure that the models remain up-to-date and capable of handling new entities or sentiment shifts.
- **Multimodal Approaches**: Combining text-based models with image or audio recognition could lead to more comprehensive sentiment analysis or entity classification, particularly in cases where context is visual or auditory.
- **Explainability and Interpretability**: As AI models become more complex, understanding how decisions are made is essential. Future work could focus on improving the transparency of these models, making them more interpretable to users and developers.
- **Domain-Specific Models**: For applications like medical NER or legal entity classification, developing domain-specific models would lead to higher accuracy by training the model with data relevant to the target industry.
