def run_tournament(players):

    current = [[pid, pid] for pid in players]

    while len(current) > 1:
        next_round = []
        for i in range(0, len(current), 2):
            p1_id, p1_power = current[i]
            p2_id, p2_power = current[i + 1]

            if p1_power > p2_power:
                next_round.append([p1_id, p2_power])
            else:
                next_round.append([p2_id, p1_power])

        current = next_round

    return current[0][0]


def solve_case(lines, idx):
    try:
        n, q = map(int, lines[idx].split())
        idx += 1
        initial = list(map(int, lines[idx].split()))
        idx += 1
        pattern = list(map(int, lines[idx].split()))
        idx += 1
    except:
        return [], idx

    pattern = [p - 1 for p in pattern]

    inv = [0] * n
    for i in range(n):
        inv[pattern[i]] = i

    visited = [False] * n
    pos_info = {}

    for i in range(n):
        if not visited[i]:
            cycle = []
            cur = i
            while not visited[cur]:
                visited[cur] = True
                cycle.append(cur)
                cur = inv[cur]

            for pos, node in enumerate(cycle):
                pos_info[node] = (cycle, pos)

    total_shuffles = 0
    results = []

    for _ in range(q):
        if idx >= len(lines):
            break
        k = int(lines[idx].strip())
        idx += 1
        total_shuffles += k

        final_order = [0] * n
        for i in range(n):
            cycle, pos = pos_info[i]
            new_pos = (pos + total_shuffles) % len(cycle)
            final_order[i] = initial[cycle[new_pos]]

        winner = run_tournament(final_order)
        results.append(str(winner))

    return results, idx


def main():

    with open("input.txt") as f:
        lines = f.readlines()


    if not lines:
        print("Empty input file.")
        return

    try:
        t = int(lines[0].strip())
    except:
        print("Invalid number of test cases.")
        return

    idx = 1
    output = []

    for _ in range(t):
        if idx >= len(lines):
            break
        res, idx = solve_case(lines, idx)
        output.extend(res)

    with open("output.txt", "w") as f:
        for line in output:
            f.write(line + "\n")


if __name__ == "__main__":
    main()
