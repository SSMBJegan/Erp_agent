# models/embeddings.py

import math


def simple_embedding(text):
    """
    Convert text into numeric vector (basic version)
    """
    text = text.lower()

    # simple character-based embedding
    vector = [ord(c) for c in text if c.isalnum()]

    return vector


def cosine_similarity(vec1, vec2):
    """
    Compute similarity between two vectors
    """
    if not vec1 or not vec2:
        return 0

    min_len = min(len(vec1), len(vec2))

    vec1 = vec1[:min_len]
    vec2 = vec2[:min_len]

    dot_product = sum(a * b for a, b in zip(vec1, vec2))

    mag1 = math.sqrt(sum(a * a for a in vec1))
    mag2 = math.sqrt(sum(b * b for b in vec2))

    if mag1 == 0 or mag2 == 0:
        return 0

    return dot_product / (mag1 * mag2)


def is_similar(text1, text2, threshold=0.7):
    """
    Check if two texts are semantically similar
    """
    vec1 = simple_embedding(text1)
    vec2 = simple_embedding(text2)

    score = cosine_similarity(vec1, vec2)

    return score >= threshold