# 🦸 System Monitor Superhero

A lightweight, local system resource dashboard built with [Streamlit](https://streamlit.io) and [psutil](https://github.com/giampaolo/psutil).

Monitor your CPU, memory, disk, network, and battery status in real-time with a live, interactive dashboard.

## Features

-   **Real-time Monitoring**: Track CPU, Memory, Disk usage, and Network traffic (Up/Down).
-   **Battery Status**: View battery percentage and charging status (for laptops).
-   **Process Explorer**: View top resource-consuming processes and filter by name.
-   **Historical Data**: Interactive timeline charts for resource history during the session.
-   **Auto-Refresh**: Live mode that updates every 2 seconds.
-   **System Info**: View OS details, host status, and boot time.
-   **Alerts**: Configurable thresholds for CPU, memory, and disk usage warnings.
-   **Export**: Download your session history as a CSV file.

## Installation

1.  Clone this repository or download the source code.
2.  Install the required dependencies:

    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

Opens in your browser at `http://localhost:8501`.

### Controls

-   **Sidebar**: Adjust alert thresholds and history length.
-   **Auto-refresh**: Toggle in the sidebar to enable continuous monitoring.
-   **Process Filter**: Type in the search box to find specific running processes.

## Requirements

-   Python 3.8+
-   `streamlit`
-   `psutil`
-   `plotly`
-   `pandas`
