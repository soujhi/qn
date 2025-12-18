import re

# --------------------------------------------------
# Roman numeral converter
# --------------------------------------------------
def roman_to_int(r):
    table = {
        "I": 1,
        "II": 2,
        "III": 3,
        "IV": 4,
        "V": 5
    }
    return table.get(r.upper())

# --------------------------------------------------
# Normalize only what is dangerous
# --------------------------------------------------
def normalize(text):
    return (
        text.replace("–", "-")
            .replace("—", "-")
            .replace("−", "-")
            .replace("‒", "-")
            .replace("\u200b", "")
            .replace("\ufeff", "")
    )

# --------------------------------------------------
# Detect Units line-by-line (CRITICAL FIX)
# --------------------------------------------------
def split_units(text):
    text = normalize(text)
    lines = text.splitlines()

    unit_headers = []
    unit_pattern = re.compile(
        r"^\s*UNIT\s*(?:-?\s*)?(I|II|III|IV|V|\d)\b",
        re.IGNORECASE
    )

    # Find unit header line numbers
    for idx, line in enumerate(lines):
        match = unit_pattern.search(line)
        if match:
            raw = match.group(1)
            unit_no = int(raw) if raw.isdigit() else roman_to_int(raw)
            if unit_no:
                unit_headers.append((unit_no, idx))

    units = {}

    for i, (unit_no, start_idx) in enumerate(unit_headers):
        end_idx = unit_headers[i + 1][1] if i + 1 < len(unit_headers) else len(lines)
        units[unit_no] = "\n".join(lines[start_idx:end_idx])

    return units

# --------------------------------------------------
# Split Part A / B / C
# --------------------------------------------------
def split_parts(unit_text):
    pattern = re.compile(r"\bPART\s*([ABC])\b", re.IGNORECASE)
    matches = list(pattern.finditer(unit_text))

    parts = {"A": "", "B": "", "C": ""}

    for i, m in enumerate(matches):
        part = m.group(1).upper()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(unit_text)
        parts[part] = unit_text[start:end].strip()

    return parts

# --------------------------------------------------
# Extract numbered questions
# --------------------------------------------------
def extract_questions(block):
    text = block.replace("\n", " ").strip()

    # Match question numbers like:
    # 1.  2)  3  10.
    pattern = re.compile(r"\b(\d{1,2})[\.\)]?\s+")

    parts = pattern.split(text)
    questions = []

    for i in range(1, len(parts), 2):
        q_no = parts[i]
        q_text = parts[i + 1].strip()
        questions.append(q_text)

    return questions


# --------------------------------------------------
# MAIN API
# --------------------------------------------------
def classify_pdf(path, extract_fn):
    text = extract_fn(path)
    unit_blocks = split_units(text)

    units = {}
    for u_no, block in unit_blocks.items():
        parts = split_parts(block)
        units[u_no] = {
            "A": extract_questions(parts["A"]),
            "B": extract_questions(parts["B"]),
            "C": extract_questions(parts["C"]),
        }

    return units
