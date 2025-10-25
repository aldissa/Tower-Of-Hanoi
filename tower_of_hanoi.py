def tower_of_hanoi(n, source, target, auxiliary):
    if n == 1:
        print(f"Pindahkan cakram 1 dari {source} ke {target}")
        return
    tower_of_hanoi(n - 1, source, auxiliary, target)
    print(f"Pindahkan cakram {n} dari {source} ke {target}")
    tower_of_hanoi(n - 1, auxiliary, target, source)

n = 3
tower_of_hanoi(n, 'A', 'C', 'B')