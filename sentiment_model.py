from transformers import pipeline

_sentiment = None

def analyze_sentiment(text: str) -> str:
    global _sentiment

    if _sentiment is None:
        _sentiment = pipeline("sentiment-analysis")

    result = _sentiment(text)[0]["label"]

    if result == "NEGATIVE":
        return "Negative"
    elif result == "POSITIVE":
        return "Positive"
    else:
        return "Neutral"
