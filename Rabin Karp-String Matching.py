from typing import List

def rabin_karp(text: str, pattern: str) -> List[int]:
    """
    Rabin-Karp string matching: return all start indices where pattern occurs in text.
    Uses a simple rolling hash with a large mod to reduce collisions (not collision-proof).
    """
    n, m = len(text), len(pattern)
    if m == 0:
        return list(range(n + 1))
    if m > n:
        return []

    base = 256
    mod = 10**9 + 7

    # Pre-compute base^(m-1) % mod
    h = pow(base, m - 1, mod)

    # Compute initial hash for pattern and first window
    pat_hash = 0
    txt_hash = 0
    for i in range(m):
        pat_hash = (base * pat_hash + ord(pattern[i])) % mod
        txt_hash = (base * txt_hash + ord(text[i])) % mod

    matches = []
    for i in range(n - m + 1):
        if pat_hash == txt_hash:
            # Possible match, verify to avoid false positive due to collisions
            if text[i:i+m] == pattern:
                matches.append(i)
        if i < n - m:
            # Roll the hash: remove text[i], add text[i+m]
            txt_hash = (txt_hash - ord(text[i]) * h) % mod
            txt_hash = (txt_hash * base + ord(text[i + m])) % mod
            txt_hash = (txt_hash + mod) % mod  # ensure non-negative

    return matches

# Example usage
if __name__ == "__main__":
    t = "abracadabra"
    p = "abra"
    print("Text:", t)
    print("Pattern:", p)
    print("Matches at indices:", rabin_karp(t, p))
    # Expected: [0, 7]