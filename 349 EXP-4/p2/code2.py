# 2. Shortest Job First
def sjf():
    time = 0
    completion = {}
    pending = processes.copy()

    while pending:
        ready = []

        for p in pending:
            if p[1] <= time:
                ready.append(p)

        if not ready:
            time += 1
            continue

        p = min(ready, key=lambda p: (p[2], p[1]))

        time = time + p[2]
        completion[p[0]] = time
        pending.remove(p)

    display("SJF", completion)