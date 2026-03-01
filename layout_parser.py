from config import ROW_Y_THRESHOLD

def group_rows(blocks):

    blocks = sorted(blocks, key=lambda b: (b["y"], b["x"]))

    rows = []
    current = []

    for block in blocks:
        if not current:
            current.append(block)
            continue

        if abs(block["y"] - current[0]["y"]) < ROW_Y_THRESHOLD:
            current.append(block)
        else:
            rows.append(current)
            current = [block]

    if current:
        rows.append(current)

    return rows