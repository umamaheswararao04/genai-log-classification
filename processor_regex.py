import re

def regex_classify(log: str):
    if re.search(r"(error|exception|failed|traceback)", log, re.I):
        return "ERROR"
    if re.search(r"(warning|disk|memory)", log, re.I):
        return "WARNING"
    if re.search(r"(unauthorized|login failed|attack|breach)", log, re.I):
        return "SECURITY"
    if re.search(r"(started|success|connected)", log, re.I):
        return "INFO"
    return "UNKNOWN"
