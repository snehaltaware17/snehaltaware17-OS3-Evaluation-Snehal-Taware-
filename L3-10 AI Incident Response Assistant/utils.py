from datetime import datetime
import os
import re

def save_report(report, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as file:
        file.write(report)

def current_time():
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")

def clean_response(response: str) -> str:
    # Drop any code fences regardless of language tag
    response = re.sub(r"```[a-zA-Z]*", "", response)

    # Keep only from the first "# Incident Report" heading onward
    match = re.search(r"# Incident Report", response)
    if match:
        response = response[match.start():]

    # Cut off anything after the Confidence Score line/value
    match = re.search(r"## Confidence Score\s*\n.*", response, re.DOTALL)
    if match:
        response = response[:match.end()]

    # Strip common trailing closing remarks the model tacks on, even
    # when they land in the same paragraph as the confidence score
    response = re.sub(
        r"\s*Please let me know if you would like.*$",
        "",
        response,
        flags=re.IGNORECASE | re.DOTALL,
    )

    return response.strip()