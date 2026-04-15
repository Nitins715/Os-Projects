import pandas as pd

def fcfs_schedule(df):
    df = df.sort_values(by="Arrival").reset_index(drop=True)
    start_time, completion, waiting, turnaround = [], [], [], []
    current_time = 0
    timeline = []

    for _, row in df.iterrows():
        if current_time < row["Arrival"]:
            current_time = row["Arrival"]
        start = current_time
        finish = start + row["Burst"]
        current_time = finish

        start_time.append(start)
        completion.append(finish)
        turnaround.append(finish - row["Arrival"])
        waiting.append(turnaround[-1] - row["Burst"])

        timeline.append({"Task": row["Task"], "Start": start, "Finish": finish})

    df["Start Time"] = start_time
    df["Completion Time"] = completion
    df["Turnaround Time"] = turnaround
    df["Waiting Time"] = waiting

    return timeline, df
