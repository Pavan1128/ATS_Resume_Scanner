import spacy

from gliner import GLiNER

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load English NLP model
nlp = spacy.load("en_core_web_sm")
# Load GLiNER model
gliner_model = GLiNER.from_pretrained(
    "urchade/gliner_small-v2.1"
)


def preprocess_text(text):

    doc = nlp(text.lower())

    tokens = []

    for token in doc:

        if not token.is_stop and not token.is_punct:

            tokens.append(token.lemma_)

    return " ".join(tokens)


def calculate_similarity(resume_text, job_description):

    resume_clean = preprocess_text(resume_text)

    jd_clean = preprocess_text(job_description)

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        [resume_clean, jd_clean]
    )

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0]

    return round(similarity * 100, 2)
def extract_requirements(text):
    
    labels = [
        "job role",
        "seniority level",
        "programming language",
        "framework or library",
        "database",
        "cloud technology",
        "developer tool",
        "AI or ML technology",
        "technical concept",
        "soft skill",
        "education",
        "experience",
        "certification",
        "job location",
        "employment type"
    ]

    entities = gliner_model.predict_entities(
        text,
        labels,
        threshold=0.40
    )

    requirements = {}

    for entity in entities:

        category = entity["label"]
        value = entity["text"].strip()

        if not value:
            continue

        if category not in requirements:
            requirements[category] = []

        # Avoid duplicate entities
        if value.lower() not in [
            item.lower() for item in requirements[category]
        ]:
            requirements[category].append(value)

    return requirements