memo = {}

def tower_of_hanoi_memo(n, source, target, auxiliary):
    key = (n, source, target, auxiliary)
    if key in memo:
        return memo[key]

    moves = []
    if n == 1:
        moves.append(f"Pindahkan cakram 1 dari {source} ke {target}")
    else:
        moves.extend(tower_of_hanoi_memo(n - 1, source, auxiliary, target))
        moves.append(f"Pindahkan cakram {n} dari {source} ke {target}")
        moves.extend(tower_of_hanoi_memo(n - 1, auxiliary, target, source))

    memo[key] = moves
    return moves

n = 3
result = tower_of_hanoi_memo(n, 'A', 'C', 'B')
for move in result:
    print(move)