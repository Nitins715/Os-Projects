import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

def plot_gantt(timeline, show=True):
    fig, ax = plt.subplots(figsize=(8, 3))
    colors = plt.cm.tab10.colors

    for i, t in enumerate(timeline):
        ax.barh(t["Task"], t["Finish"] - t["Start"], left=t["Start"], color=colors[i % 10])
        ax.text((t["Start"] + t["Finish"]) / 2, i, t["Task"], ha="center", va="center", color="white")

    ax.set_xlabel("Time")
    ax.set_ylabel("Tasks")
    ax.set_title("Gantt Chart")
    ax.invert_yaxis()

    if show:
        st.pyplot(fig, use_container_width=True)
    else:
        return fig
