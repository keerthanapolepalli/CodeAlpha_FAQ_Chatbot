from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from faq_data import faqs


# Extract questions from FAQ dataset
questions = [faq["question"] for faq in faqs]

# Convert questions into numerical vectors
vectorizer = TfidfVectorizer(stop_words='english')

faq_vectors = vectorizer.fit_transform(questions)


def get_answer(user_question):

    # Convert user question into a vector
    user_vector = vectorizer.transform([user_question])

    # Calculate similarity with stored questions
    similarity_scores = cosine_similarity(
        user_vector, faq_vectors
    )

    # Find the most similar question
    best_match_index = similarity_scores.argmax()

    # Get the highest similarity score
    best_score = similarity_scores[0][best_match_index]

    # Set minimum similarity threshold
    if best_score < 0.4:
        return "Sorry, I couldn't understand your question. Please try asking differently."

    # Return the matching answer
    return faqs[best_match_index]["answer"]