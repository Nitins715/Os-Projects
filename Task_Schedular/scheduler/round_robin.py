import pandas as pd

def round_robin_schedule(df, quantum=2):
    df = df.sort_values(by="Arrival").reset_index(drop=True)
    n = len(df)
    remaining_burst = df["Burst"].tolist()
    current_time = 0
    completed = 0
    queue = []
    timeline = []
    start_times = [-1] * n
    completion = [0] * n

    while completed < n:
        # Add all processes that have arrived by current_time
        for i in range(n):
            if df.loc[i, "Arrival"] <= current_time and i not in queue and remaining_burst[i] > 0:
                queue.append(i)

        if not queue:
            current_time += 1
            continue

        idx = queue.pop(0)
        task_name = df.loc[idx, "Task"]

        if start_times[idx] == -1:
            start_times[idx] = current_time

        exec_time = min(quantum, remaining_burst[idx])
        start = current_time
        finish = start + exec_time
        current_time = finish
        remaining_burst[idx] -= exec_time

        timeline.append({"Task": task_name, "Start": start, "Finish": finish})

        # Add newly arrived tasks during this quantum
        for i in range(n):
            if (
                df.loc[i, "Arrival"] > start
                and df.loc[i, "Arrival"] <= current_time
                and i not in queue
                and remaining_burst[i] > 0
            ):
                queue.append(i)

        if remaining_burst[idx] > 0:
            queue.append(idx)
        else:
            completion[idx] = current_time
            completed += 1

    turnaround, waiting = [], []
    for i in range(n):
        tat = completion[i] - df.loc[i, "Arrival"]
        wt = tat - df.loc[i, "Burst"]
        turnaround.append(tat)
        waiting.append(wt)

    df["Completion Time"] = completion
    df["Turnaround Time"] = turnaround
    df["Waiting Time"] = waiting

    return timeline, df
