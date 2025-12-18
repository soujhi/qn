def format_part_a(partA):
    output = ["PART A"]
    q_no = 1
    for q in partA:
        output.append(f"{q_no}. {q}")
        q_no += 1
    return "\n".join(output), q_no


def format_or_pair(q_no, pair):
    q1, q2 = pair
    return (
        f"{q_no}. {q1}\n"
        f"    (OR)\n"
        f"{q_no}. {q2}"
    )


def format_part_b(partB, start_no):
    output = ["PART B"]
    q_no = start_no
    for entry in partB:
        output.append(format_or_pair(q_no, entry["or"]))
        q_no += 1
    return "\n".join(output), q_no


def format_part_c(partC, start_no):
    if partC is None:
        return None

    output = ["PART C"]
    output.append(format_or_pair(start_no, partC["or"]))
    return "\n".join(output)


def format_exam(paper):
    sections = []

    # PART A
    partA_text, next_no = format_part_a(paper["PartA"])
    sections.append(partA_text)

    # PART B
    partB_text, next_no = format_part_b(paper["PartB"], next_no)
    sections.append(partB_text)

    # PART C (OPTIONAL)
    partC_text = format_part_c(paper.get("PartC"), next_no)
    if partC_text:
        sections.append(partC_text)

    return "\n\n".join(sections)
