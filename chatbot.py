import json
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('punkt_tab')

with open('faq.json', 'r', encoding='utf-8') as file:
    faqs = json.load(file)

questions = [faq["question"] for faq in faqs]
answers = [faq["answer"] for faq in faqs]

stop_words = set(stopwords.words('english'))

def preprocess(text):

    tokens = word_tokenize(text.lower())

    tokens = [word for word in tokens if word.isalnum()]

    tokens = [word for word in tokens if word not in stop_words]

    return " ".join(tokens)

processed_questions = [preprocess(q) for q in questions]

vectorizer = TfidfVectorizer()

question_vectors = vectorizer.fit_transform(processed_questions)

def get_response(user_input):

    processed_input = preprocess(user_input)

    user_vector = vectorizer.transform([processed_input])

    similarity = cosine_similarity(user_vector, question_vectors)

    index = similarity.argmax()

    score = similarity[0][index]

    if score > 0.2:
        return answers[index]
    else:
        return "Sorry, I couldn't find a matching answer."