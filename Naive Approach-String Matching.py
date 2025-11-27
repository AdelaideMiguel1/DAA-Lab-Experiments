from typing import List

def naive_search(text: str, pattern: str) -> List[int]:
    """
    Return all start indices where pattern occurs in text using the naive approach.
    """
    n, m = len(text), len(pattern)
    if m == 0:
        # Convention: empty pattern occurs at every position
        return list(range(n + 1))
    if m > n:
        return []

    positions = []
    for i in range(n - m + 1):
        if text[i:i+m] == pattern:
            positions.append(i)
    return positions

# Optional: quick demonstration
if __name__ == "__main__":
    t = "abracadabra"
    p = "abra"
    print("Text:", t)
    print("Pattern:", p)
    print("Occurrences at indices:", naive_search(t, p))
    # Expected: [0, 7]