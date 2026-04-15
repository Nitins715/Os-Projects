import pandas as pd

def sjf_schedule(df):
    df = df.sort_values(by=["Arrival"]).reset_index(drop=True)
    n = len(df)
    remaining_time = df["Burst"].tolist()
    completion = [0] * n
    waiting = [0] * n
    turnaround = [0] * n
    timeline = []

    current_time = 0
    completed = 0
    prev_task = None

    while completed != n:
        # Find available processes
        available = [
            (i, remaining_time[i])
            for i in range(n)
            if df.loc[i, "Arrival"] <= current_time and remaining_time[i] > 0
        ]

        if not available:
            current_time += 1
            continue

        # Pick task with shortest remaining time
        idx = min(available, key=lambda x: x[1])[0]
        task_name = df.loc[idx, "Task"]

        # If CPU switches task, add timeline record
        if prev_task != task_name:
            if prev_task is not None:
                timeline[-1]["Finish"] = current_time
            timeline.append({"Task": task_name, "Start": current_time, "Finish": current_time + 1})
        else:
            timeline[-1]["Finish"] += 1

        prev_task = task_name
        remaining_time[idx] -= 1
        current_time += 1

        # If process completes
        if remaining_time[idx] == 0:
            completion[idx] = current_time
            completed += 1

    # Compute turnaround and waiting times
    for i in range(n):
        turnaround[i] = completion[i] - df.loc[i, "Arrival"]
        waiting[i] = turnaround[i] - df.loc[i, "Burst"]

    df["Completion Time"] = completion
    df["Turnaround Time"] = turnaround
    df["Waiting Time"] = waiting

    return timeline, df
