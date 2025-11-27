
def min_moves(start, target):
    moves = 0
    for s, t in zip(start, target):
        diff = abs(int(s) - int(t))
        moves += min(diff, 10 - diff)
    return moves


start = "1234"
target = "3456"
print("Minimum moves:", min_moves(start, target))