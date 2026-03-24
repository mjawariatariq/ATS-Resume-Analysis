# backend/models/matching_engine.py

# backend/models/matching_engine.py

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def match_resume_to_job(resume_text: str, job_description: str) -> int:
    documents = [resume_text, job_description]

    # Convert text to vectors using TF-IDF
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    # Compute cosine similarity
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    # Convert to percentage score
    score = int(similarity[0][0] * 100)
    return score

def rank_candidates(resume_list, job_description):
    scores = []

    for resume in resume_list:
        score = match_resume_to_job(resume, job_description)
        scores.append(score)

    ranked = sorted(zip(resume_list, scores), key=lambda x: x[1], reverse=True)
    return ranked
