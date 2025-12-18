import random
from backend.parser import extract_text_from_pdf
from backend.classifier import classify_pdf


# --------------------------------------------------
# CAT PAPER GENERATION (FLEXIBLE, NEVER FAILS)
# --------------------------------------------------
def generate_cat(path):
    units = classify_pdf(path, extract_text_from_pdf)

    if len(units) < 3:
        raise ValueError(
            f"CAT requires at least 3 units, found {list(units.keys())}"
        )

    selected_units = sorted(units.keys())[:3]

    partA = []
    partB = []
    partC = None

    # ---------- Part A ----------
    required = [2, 2, 1]
    for u, req in zip(selected_units, required):
        available = units[u]["A"]
        if available:
            partA.extend(
                random.sample(available, min(req, len(available)))
            )

    # ---------- Part B ----------
    chosen_B = random.sample(selected_units, 2)
    for u in chosen_B:
        if len(units[u]["B"]) >= 2:
            partB.append({
                "unit": u,
                "or": random.sample(units[u]["B"], 2)
            })

    # ---------- Part C ----------
    remaining = [u for u in selected_units if u not in chosen_B][0]
    if len(units[remaining]["C"]) >= 2:
        partC = {
            "unit": remaining,
            "or": random.sample(units[remaining]["C"], 2)
        }

    return {
        "PartA": partA,
        "PartB": partB,
        "PartC": partC
    }


# --------------------------------------------------
# END SEM PAPER GENERATION (STRICT)
# --------------------------------------------------
def generate_endsem(path):
    units = classify_pdf(path, extract_text_from_pdf)

    partA = []
    partB = []

    for u in sorted(units.keys()):
        if len(units[u]["A"]) >= 2:
            partA.extend(random.sample(units[u]["A"], 2))

        if len(units[u]["B"]) >= 2:
            partB.append({
                "unit": u,
                "or": random.sample(units[u]["B"], 2)
            })

    valid_c = [u for u in units if len(units[u]["C"]) >= 2]
    if not valid_c:
        raise ValueError("No unit has enough Part C questions")

    chosen = random.choice(valid_c)
    partC = {
        "unit": chosen,
        "or": random.sample(units[chosen]["C"], 2)
    }

    return {
        "PartA": partA,
        "PartB": partB,
        "PartC": partC
    }


# --------------------------------------------------
# MAIN ENTRY POINT (THIS WAS MISSING)
# --------------------------------------------------
def generate_paper(path, exam_type):
    exam_type = exam_type.upper().strip()

    if exam_type == "CAT":
        return generate_cat(path)
    elif exam_type == "ENDSEM":
        return generate_endsem(path)
    else:
        raise ValueError("Invalid exam type")
import random
from backend.parser import extract_text_from_pdf
from backend.classifier import classify_pdf


# --------------------------------------------------
# CAT PAPER GENERATION (FLEXIBLE, NEVER FAILS)
# --------------------------------------------------
def generate_cat(path):
    units = classify_pdf(path, extract_text_from_pdf)

    if len(units) < 3:
        raise ValueError(
            f"CAT requires at least 3 units, found {list(units.keys())}"
        )

    selected_units = sorted(units.keys())[:3]

    partA = []
    partB = []
    partC = None

    # ---------- Part A ----------
    required = [2, 2, 1]
    for u, req in zip(selected_units, required):
        available = units[u]["A"]
        if available:
            partA.extend(
                random.sample(available, min(req, len(available)))
            )

    # ---------- Part B ----------
    chosen_B = random.sample(selected_units, 2)
    for u in chosen_B:
        if len(units[u]["B"]) >= 2:
            partB.append({
                "unit": u,
                "or": random.sample(units[u]["B"], 2)
            })

    # ---------- Part C ----------
    remaining = [u for u in selected_units if u not in chosen_B][0]
    if len(units[remaining]["C"]) >= 2:
        partC = {
            "unit": remaining,
            "or": random.sample(units[remaining]["C"], 2)
        }

    return {
        "PartA": partA,
        "PartB": partB,
        "PartC": partC
    }


# --------------------------------------------------
# END SEM PAPER GENERATION (STRICT)
# --------------------------------------------------
def generate_endsem(path):
    units = classify_pdf(path, extract_text_from_pdf)

    partA = []
    partB = []

    for u in sorted(units.keys()):
        if len(units[u]["A"]) >= 2:
            partA.extend(random.sample(units[u]["A"], 2))

        if len(units[u]["B"]) >= 2:
            partB.append({
                "unit": u,
                "or": random.sample(units[u]["B"], 2)
            })

    valid_c = [u for u in units if len(units[u]["C"]) >= 2]
    if not valid_c:
        raise ValueError("No unit has enough Part C questions")

    chosen = random.choice(valid_c)
    partC = {
        "unit": chosen,
        "or": random.sample(units[chosen]["C"], 2)
    }

    return {
        "PartA": partA,
        "PartB": partB,
        "PartC": partC
    }


# --------------------------------------------------
# MAIN ENTRY POINT (THIS WAS MISSING)
# --------------------------------------------------
def generate_paper(path, exam_type):
    exam_type = exam_type.upper().strip()

    if exam_type == "CAT":
        return generate_cat(path)
    elif exam_type == "ENDSEM":
        return generate_endsem(path)
    else:
        raise ValueError("Invalid exam type")
