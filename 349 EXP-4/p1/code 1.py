# 1. First-Come, First-Served
def fcfs():
    time = 0
    completion = {}

    pending = sorted(processes, key=lambda p: p[1])

    for p in pending:
        time = max(time, p[1])
        time = time + p[2]
        completion[p[0]] = time