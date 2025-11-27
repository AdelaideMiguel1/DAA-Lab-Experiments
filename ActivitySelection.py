from typing import List, Tuple

def activity_selection(activities: List[Tuple[int, int]]) -> List[int]:
    # activities: list of (start, end)
    acts = sorted(enumerate(activities), key=lambda x: x[1][1])
    chosen = []
    last_end = -float('inf')
    for idx, (start, end) in acts:
        if start >= last_end:
            chosen.append(idx)
            last_end = end
    return sorted(chosen)

# Example test
if __name__ == "__main__":
    activities = [(1, 3), (2, 5), (4, 6), (6, 7)]
    result = activity_selection(activities)
    print("Selected activity indices:", result)
    # If you want the actual activities:
    print("Selected activities:", [activities[i] for i in result])