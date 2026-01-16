from processor_regex import regex_classify
from processor_bert import bert_classify
from processor_llm import llm_classify

CONFIDENCE_THRESHOLD = 0.7

def classify_log(log: str):
    # Step 1: Regex (fast rules)
    label = regex_classify(log)
    if label != "UNKNOWN":
        return label, "REGEX"

    # Step 2: BERT (ML)
    bert_label, confidence = bert_classify(log)
    if bert_label and confidence >= CONFIDENCE_THRESHOLD:
        return bert_label, "BERT"

    # Step 3: LLM (GenAI fallback)
    llm_label = llm_classify(log)
    return llm_label, "LLM"


if __name__ == "__main__":
    test_logs = [
        "Database connection failed due to timeout",
        "Unauthorized login attempt detected",
        "Service started successfully on port 8080",
        "Disk usage warning at 90 percent"
    ]

    for log in test_logs:
        label, source = classify_log(log)
        print(f"LOG: {log}")
        print(f" → CLASS: {label} (via {source})\n")
