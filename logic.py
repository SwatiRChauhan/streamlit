from config import IMPORTANT_OBJECTS, VERY_CLOSE, CLOSE

def get_position(x1, x2, width):
    center = (x1 + x2) // 2

    if center < width // 3:
        return "left"
    elif center > 2 * width // 3:
        return "right"
    return "center"


def estimate_distance(x1, x2):
    size = x2 - x1

    if size > VERY_CLOSE:
        return "very close"
    elif size > CLOSE:
        return "close"
    return "far"


def decide_alert(detections, wall, path, width):
    # Priority 1: Danger
    for obj in detections:
        x1, _, x2, _ = obj["box"]
        label = obj["label"]

        if label in IMPORTANT_OBJECTS:
            pos = get_position(x1, x2, width)
            dist = estimate_distance(x1, x2)

            if dist == "very close":
                return f"Stop! {label} very close"

            if pos == "center":
                return f"{label} ahead"

            if pos == "left":
                return f"{label} left, move right"

            if pos == "right":
                return f"{label} right, move left"

    # Priority 2: Wall
    if wall:
        return "Wall nearby"

    # Priority 3: Path
    if path == "blocked":
        return "Path not clear"

    return "Path clear"