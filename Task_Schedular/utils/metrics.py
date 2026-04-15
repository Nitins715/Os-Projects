def calculate_metrics(df):
    avg_wait = df["Waiting Time"].mean()
    avg_tat = df["Turnaround Time"].mean()
    return avg_wait, avg_tat
