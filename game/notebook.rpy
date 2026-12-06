#YOUR NOTEBOOK
label open_notebook:
    n "Detective Shaw examines his notebook."
    if len(clues_found) == 0:
        n "You have not discovered any evidence yet."
    else:
        n "Evidence collected so far:"

        if "bloody_letter" in clues_found:
            n "The Bloody Letter."

        if "broken_clock" in clues_found:
            n "The Broken Clock."

        if "muddy_footprints" in clues_found:
            n "The Muddy Footprints."

        if "missing_key" in clues_found:
            n "The Missing Locker Key."
    return