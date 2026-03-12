def max_non_adjacent(positions):
    """
    Given a sorted list of positions, return the maximum number
    of positions we can select such that no two are adjacent
    (i.e., differ by more than 1 in the original array).
    Uses greedy left-to-right selection (optimal for this problem).
    """
    count = 0
    last_picked = -2  # sentinel: no position picked yet
    for pos in positions:
        if pos - last_picked > 1:
            count += 1
            last_picked = pos
    return count


def solve():
    n = int(input())
    a = list(map(int, input().split()))

    # Group positions by dish type (0-indexed positions)
    positions_of = {}
    for i in range(n):
        positions_of.setdefault(a[i], []).append(i)

    best_count = -1
    best_type = None

    # Evaluate each dish type
    for dish_type in sorted(positions_of):   # sorted → smallest type wins ties naturally
        count = max_non_adjacent(positions_of[dish_type])
        if count > best_count:
            best_count = count
            best_type = dish_type

    print(best_count)


T = int(input())
for _ in range(T):
    solve()