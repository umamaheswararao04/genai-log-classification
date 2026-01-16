def llm_classify(log: str):
    log = log.lower()

    if "attack" in log or "breach" in log:
        return "SECURITY"
    if "timeout" in log or "crash" in log:
        return "ERROR"
    if "warning" in log:
        return "WARNING"

    return "INFO"
