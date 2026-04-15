import streamlit as st
import pandas as pd
import time
from utils.gantt_chart import plot_gantt
from scheduler.fcfs import fcfs_schedule
from scheduler.sjf import sjf_schedule
from scheduler.priority import priority_schedule
from scheduler.round_robin import round_robin_schedule

st.set_page_config(
    page_title="Task Scheduler Timekeeper",
    page_icon="🕒",
    layout="wide"
)

st.markdown("<h1 style='text-align:center; color:#2a9d8f;'>🕒 Task Scheduler Timekeeper</h1>", unsafe_allow_html=True)
st.write("Simulate CPU scheduling algorithms visually — FCFS, SJF, Priority, and Round Robin.")


tab1, tab2, tab3 = st.tabs(["📋 Task Input", "🎬 Simulation", "📈 Analytics"])

# ---------------- TAB 1: INPUT ----------------
with tab1:
    st.sidebar.header("🧾 Add Tasks")

    num_tasks = st.sidebar.number_input("Number of Tasks", min_value=1, max_value=10, value=3)
    tasks = []

    for i in range(num_tasks):
        st.sidebar.markdown(f"**Task {i+1}**")
        name = st.sidebar.text_input(f"Task {i+1} Name", f"T{i+1}")
        arrival = st.sidebar.number_input(f"Arrival Time (T{i+1})", min_value=0, value=i)
        burst = st.sidebar.number_input(f"Burst Time (T{i+1})", min_value=1, value=3)
        priority = st.sidebar.number_input(f"Priority (T{i+1})", min_value=1, max_value=10, value=5)
        tasks.append({"Task": name, "Arrival": arrival, "Burst": burst, "Priority": priority})

    algorithm = st.selectbox("Select Scheduling Algorithm", ["FCFS", "SJF", "Priority", "Round Robin"])

    if algorithm == "Round Robin":
        quantum = st.number_input("Enter Time Quantum", min_value=1, value=2)
    else:
        quantum = None

    st.session_state["tasks"] = tasks
    st.session_state["algorithm"] = algorithm
    st.session_state["quantum"] = quantum

    st.success("✅ Tasks and algorithm configured! Move to the Simulation tab.")

# ---------------- TAB 2: SIMULATION ----------------
with tab2:
    st.subheader("🎬 Live Simulation")

    if "tasks" not in st.session_state:
        st.warning("Please configure tasks first in the 'Task Input' tab.")
    else:
        tasks = st.session_state["tasks"]
        algorithm = st.session_state["algorithm"]
        quantum = st.session_state["quantum"]

        df_tasks = pd.DataFrame(tasks)

        start_btn = st.button("▶️ Start Simulation")

        if start_btn:
            # Choose algorithm
            if algorithm == "FCFS":
                timeline, results = fcfs_schedule(df_tasks)
            elif algorithm == "SJF":
                timeline, results = sjf_schedule(df_tasks)
            elif algorithm == "Priority":
                timeline, results = priority_schedule(df_tasks)
            elif algorithm == "Round Robin":
                timeline, results = round_robin_schedule(df_tasks, quantum=quantum)

            # Create containers for dynamic UI
            progress_bar = st.progress(0)
            status = st.empty()
            chart_placeholder = st.empty()

            total_time = results["Completion Time"].max()

            # Animate task execution
            current_time = 0
            executed = []

            while current_time <= total_time:
                active_tasks = [t for t in timeline if t["Start"] <= current_time < t["Finish"]]

                if active_tasks:
                    current_task = active_tasks[0]["Task"]
                    status.markdown(f"🟢 Running Task: **{current_task}** at Time {current_time}")
                else:
                    status.markdown(f"⚙️ Idle at Time {current_time}")

                progress = int((current_time / total_time) * 100)
                progress_bar.progress(progress)

                executed = [t for t in timeline if t["Finish"] <= current_time]
                chart_placeholder.pyplot(plot_gantt(executed, show=False))

                time.sleep(0.2)
                current_time += 1

            # Final chart
            chart_placeholder.pyplot(plot_gantt(timeline, show=False))
            st.success("✅ Simulation Complete!")

            # Store results for next tab
            st.session_state["results"] = results
            st.session_state["timeline"] = timeline

# ---------------- TAB 3: ANALYTICS ----------------
with tab3:
    st.subheader("📈 Task Performance Metrics")

    if "results" not in st.session_state:
        st.info("Run a simulation first.")
    else:
        results = st.session_state["results"]
        timeline = st.session_state["timeline"]

        st.dataframe(results, use_container_width=True)

        avg_wait = results["Waiting Time"].mean()
        avg_tat = results["Turnaround Time"].mean()

        st.metric("Average Waiting Time", f"{avg_wait:.2f}")
        st.metric("Average Turnaround Time", f"{avg_tat:.2f}")

        st.markdown("### Final Gantt Chart")
        plot_gantt(timeline)
