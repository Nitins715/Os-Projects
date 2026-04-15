# 🕒 Task Scheduler Timekeeper

Task Scheduler Timekeeper is a Python-based web application built with **Streamlit** that visually simulates CPU scheduling algorithms. It provides an intuitive interface to add tasks, visualize their execution over time with animated Gantt charts, and analyze their performance metrics.

## ✨ Features

- **Multiple Algorithms Supported**: 
  - First-Come, First-Served (FCFS)
  - Shortest Job First (SJF)
  - Priority Scheduling
  - Round Robin (RR)
- **Live Simulation**: Watch the CPU scheduling happen in real-time with an animated Gantt chart and progress bar.
- **Detailed Analytics**: Automatically calculates and displays metrics like:
  - Average Waiting Time
  - Average Turnaround Time
  - Final precise Gantt chart
- **Configurable Tasks**: Set Arrival Time, Burst Time, Priority, and Time Quantum for each task through a simple sidebar interface.

## 🛠️ Technology Stack

- **Python**: Core logic and algorithms.
- **Streamlit**: For the interactive web interface.
- **Pandas**: To handle task data tabularly.
- **Matplotlib**: For rendering the Gantt charts dynamically.

## 🚀 How to Run

Follow these steps to run the application locally on your machine:

1. **Clone or download the repository** (if you haven't already).
2. **Navigate** to the project directory in your terminal:
   ```bash
   cd "Task_Schedular"
   ```
3. **Install the required dependencies** using `pip`:
   ```bash
   pip install streamlit pandas matplotlib
   ```
4. **Run the Streamlit application**:
   ```bash
   streamlit run app.py
   ```
5. **Open your browser** and navigate to the local URL provided by Streamlit (usually `http://localhost:8501`).

## 📁 Project Structure

- `app.py`: The main Streamlit application script containing the UI and simulation logic.
- `scheduler/`: Contains the implementation of various CPU scheduling algorithms (`fcfs.py`, `sjf.py`, `priority.py`, `round_robin.py`).
- `utils/`: Contains utility scripts, like `gantt_chart.py` for rendering the timeline visual representation.
- `assets/`: Directory for storing additional assets (e.g., images).

## 🎮 How to Use

1. **📋 Task Input Tab**: Configure the number of tasks, assign properties (Burst Time, Arrival Time, Priority), and select a Scheduling algorithm.
2. **🎬 Simulation Tab**: Click **Start Simulation** to watch tasks execute visually over a timeline.
3. **📈 Analytics Tab**: Examine the calculated performance metrics and finalized Gantt chart for the session.
