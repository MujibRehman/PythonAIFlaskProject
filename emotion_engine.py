from collections import Counter
import re


EMOTION_LEXICON = {
    "joy": {
        "happy",
        "joy",
        "great",
        "excited",
        "love",
        "awesome",
        "amazing",
        "proud",
        "grateful",
        "smile",
        "win",
        "excellent",
        "delighted",
        "confident",
    },
    "sadness": {
        "sad",
        "down",
        "upset",
        "hurt",
        "cry",
        "lonely",
        "tired",
        "miss",
        "depressed",
        "broken",
        "disappointed",
        "unhappy",
    },
    "anger": {
        "angry",
        "mad",
        "furious",
        "annoyed",
        "hate",
        "frustrated",
        "rage",
        "irritated",
        "disgusted",
        "offended",
    },
    "fear": {
        "afraid",
        "scared",
        "worried",
        "anxious",
        "nervous",
        "panic",
        "unsafe",
        "terrified",
        "uncertain",
        "stress",
    },
}

STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "but",
    "by",
    "for",
    "from",
    "i",
    "in",
    "is",
    "it",
    "my",
    "of",
    "on",
    "or",
    "so",
    "that",
    "the",
    "this",
    "to",
    "was",
    "we",
    "with",
}


def tokenize(text):
    return re.findall(r"[a-zA-Z']+", text.lower())


def extract_keywords(tokens, limit=6):
    counts = Counter(token for token in tokens if token not in STOPWORDS and len(token) > 2)
    return [word for word, _ in counts.most_common(limit)]


def analyze_text(text):
    if not text.strip():
        return {
            "success": False,
            "message": "Please enter some text before running the analysis.",
        }

    tokens = tokenize(text)
    emotion_scores = {}

    for emotion, keywords in EMOTION_LEXICON.items():
        emotion_scores[emotion] = sum(1 for token in tokens if token in keywords)

    top_emotion = max(emotion_scores, key=emotion_scores.get)
    total_matches = sum(emotion_scores.values())
    confidence = round((emotion_scores[top_emotion] / total_matches) * 100, 1) if total_matches else 0.0

    if total_matches == 0:
        top_emotion = "neutral"

    return {
        "success": True,
        "top_emotion": top_emotion,
        "emotion_scores": emotion_scores,
        "confidence": confidence,
        "keywords": extract_keywords(tokens),
        "word_count": len(tokens),
    }
