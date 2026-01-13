"""
Phase 5 Upgrade: Decision Logic + Summary + Suggestions
(No external libraries required)
"""

from typing import Dict

def map_to_label(prediction: int, confidence: float) -> Dict:
    """
    Convert numeric prediction & confidence into human-readable label and message.
    """
    score = int(confidence * 100)

    if score >= 70:
        label = "SAFE"
        message = "Content is safe to publish ✅"
    elif score >= 40:
        label = "REVIEW"
        message = "Content may need revision ⚠️"
    else:
        label = "UNSAFE"
        message = "Content is unsafe ❌"

    return {
        "score": score,
        "label": label,
        "message": message
    }

def generate_summary(text: str, num_sentences: int = 5) -> str:
    """
    Generate a simple summary by taking the first `num_sentences` sentences.
    Works without any external libraries.
    """
    sentences = text.split(".")
    sentences = [s.strip() for s in sentences if s.strip()]
    summary = ". ".join(sentences[:num_sentences])
    if summary:
        summary += "."
    return summary

def suggest_improvements(label: str) -> str:
    """
    Suggest improvements based on the label.
    """
    if label == "SAFE":
        return "Content looks good. No changes needed."
    elif label == "REVIEW":
        return "Consider shortening sentences, reducing unclear words, or reviewing tone."
    else:
        return "Content may be unsafe. Remove or rephrase controversial/violent parts."


# Example usage
if __name__ == "__main__":
    test_text = "This is a test article. It contains some text. It may need reviewing. Another sentence here. End of example."
    decision = map_to_label(0, 0.55)
    summary = generate_summary(test_text)
    suggestions = suggest_improvements(decision["label"])
    print(decision)
    print("Summary:", summary)
    print("Suggestions:", suggestions)
