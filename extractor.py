import re

DATE_REGEX = r"\d{4}-\d{2}-\d{2}"
PATENT_REGEX = r"\b\d{7,8}\b"


def extract_data(rows):

    data = {
        "filing_date": None,
        "inventor": None,
        "attorney_docket": None,
        "us_patents": []
    }

    for row in rows:
        texts = [b["text"] for b in row]
        line = " ".join(texts)

        # Filing date
        if "Filing Date" in line:
            match = re.search(DATE_REGEX, line)
            if match:
                data["filing_date"] = match.group()

        # Inventor
        if "First Named Inventor" in line:
            data["inventor"] = texts[-1]

        # Attorney docket
        if "Attorney Docket Number" in line:
            data["attorney_docket"] = texts[-1]

        # Patent detection
        patent_match = re.search(PATENT_REGEX, line)
        date_match = re.search(DATE_REGEX, line)

        if patent_match:
            data["us_patents"].append({
                "patent_number": patent_match.group(),
                "date": date_match.group() if date_match else None
            })

    return data