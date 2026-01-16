from processor_regex import regex_classify
from processor_bert import bert_classify
from processor_llm import llm_classify


def classify_log(log):
    print("\n--------------------------------")
    print("LOG MESSAGE:")
    print(log)

    # Regex
    regex_label = regex_classify(log)
    if regex_label != "UNKNOWN":
        print("CLASSIFIED USING: REGEX")
        print("FINAL LABEL:", regex_label)
        return

    # BERT
    bert_label, confidence = bert_classify(log)
    if bert_label:
        print("CLASSIFIED USING: BERT")
        print("CONFIDENCE:", round(confidence, 2))
        print("FINAL LABEL:", bert_label)
        return

    # LLM fallback
    llm_label = llm_classify(log)
    print("CLASSIFIED USING: LLM (GenAI)")
    print("FINAL LABEL:", llm_label)


if __name__ == "__main__":
    sample_logs = [
        "alpha.osapi_compute.wsgi.server returned 404 error",
        "System crashed due to driver error",
        "Multiple login failures occurred on user account",
        "Disk usage warning at 90 percent",
        "Random meaningless sentence"
    ]

    for log in sample_logs:
        classify_log(log)
