"""Worked solution for 33 · Generate compatible configurations."""


def configurations(names, k, conflicts):
    blocked = {name: set() for name in names}
    for first, second in conflicts:
        blocked[first].add(second)
        blocked[second].add(first)

    results = []
    chosen = []

    def search(start):
        needed = k - len(chosen)
        if needed == 0:
            results.append(tuple(chosen))
            return
        for index in range(start, len(names) - needed + 1):
            candidate = names[index]
            if any(name in blocked[candidate] for name in chosen):
                continue
            chosen.append(candidate)
            search(index + 1)
            chosen.pop()

    search(0)
    return results
