# 3. Round Robin
def round_robin(quantum):
    time = 0
    completion = {}
    remaining = {}
    queue = []

    pending = sorted(processes, key=lambda p: p[1])

    for p in processes:
        remaining[p[0]] = p[2]

    while pending or queue:

        # Add arrived processes to the queue
        while pending and pending[0][1] <= time:
            queue.append(pending.pop(0))

        if not queue:
            time += 1
            continue

        p = queue.pop(0)
        pid = p[0]

        # Execute for a maximum of one quantum
        duration = min(quantum, remaining[pid])
        time += duration
        remaining[pid] -= duration

        # Add newly arrived processes
        while pending and pending[0][1] <= time:
            queue.append(pending.pop(0))

        if remaining[pid] == 0:
            completion[pid] = time
        else:
            queue.append(p)

    display("Round Robin", completion)