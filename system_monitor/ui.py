"""
ui.py
Streamlit UI helper functions that keep app.py tidy.
"""

import streamlit as st
from typing import List, Dict, Any
import plotly.graph_objects as go
import pandas as pd


def render_header():
    st.set_page_config(page_title="System Monitor Superhero", layout="wide")
    st.title("🦸 System Monitor Superhero")
    st.markdown(
        "A lightweight, local system resource dashboard. "
        "Samples once each Streamlit run (on interaction). "
        "Use the controls in the sidebar to adjust options."
    )


def render_metrics_row(latest: Dict[str, Any], health_score: float):
    # dynamic columns based on whether we have battery info
    has_battery = "battery" in latest
    cols = st.columns(5) if has_battery else st.columns(4)
    
    cols[0].metric("CPU %", f"{latest.get('cpu', 0.0):.1f}%")
    cols[1].metric("Memory %", f"{latest.get('memory', 0.0):.1f}%")
    cols[2].metric("Disk %", f"{latest.get('disk', 0.0):.1f}%")
    
    up = latest.get("net_up_mbps", 0.0)
    down = latest.get("net_down_mbps", 0.0)
    cols[3].metric("Net Up/Down (Mbps)", f"{up:.1f} / {down:.1f}")

    if has_battery:
        batt = latest["battery"]
        # Plugged status icon
        icon = "🔌" if batt.get("power_plugged") else "🔋"
        cols[4].metric("Battery", f"{batt.get('percent', 0)}%", f"{icon}")

    # health score (prominent)
    st.markdown("---")
    st.metric("System Health Score", f"{health_score}/100")



def plot_timeline(title: str, timestamps: List[float], values: List[float], height: int = 280):
    if not timestamps or not values:
        st.info(f"No {title.lower()} history yet — interact or 'Sample now'.")
        return

    # convert timestamps to relative seconds for readability
    start = timestamps[0]
    x = [t - start for t in timestamps]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=values, mode="lines+markers", name=title))
    fig.update_layout(title=f"{title} (recent samples)", xaxis_title="seconds since start", yaxis_title=title, height=height)
    st.plotly_chart(fig, use_container_width=True)


def render_top_processes(procs: List[Dict[str, Any]]):
    st.subheader("Top processes")
    if not procs:
        st.info("No process data available yet.")
        return
    df = pd.DataFrame(procs)
    # format numeric columns
    if "cpu_percent" in df.columns:
        df["cpu_percent"] = df["cpu_percent"].map(lambda v: f"{v:.1f}")
    if "memory_percent" in df.columns:
        df["memory_percent"] = df["memory_percent"].map(lambda v: f"{v:.2f}")
    st.dataframe(df, use_container_width=True)


def render_alerts(alerts: List[Dict[str, Any]]):
    st.subheader("Alerts")
    if not alerts:
        st.success("No active alerts — system looks healthy.")
        return
    for a in alerts:
        level = a.get("level", "info")
        text = f"**{a.get('type')}** — {a.get('msg')}"
        if level == "critical":
            st.error(text)
        elif level == "warning":
            st.warning(text)
        else:
            st.info(text)


def download_history_csv(history: Dict) -> None:
    """
    Provide a download button to get history as CSV (pandas DataFrame).
    """
    try:
        import pandas as pd
    except Exception:
        st.info("Pandas not available; cannot export.")
        return

    df = pd.DataFrame({
        "timestamp": history.get("timestamps", []),
        "cpu": history.get("cpu", []),
        "memory": history.get("memory", []),
        "disk": history.get("disk", []),
        "net_sent_bytes": history.get("net_sent", []),
        "net_recv_bytes": history.get("net_recv", []),
    })
    if df.empty:
        st.info("No history to export.")
        return

    csv = df.to_csv(index=False)
    st.download_button(label="Download history CSV", data=csv, file_name="system_history.csv", mime="text/csv")
