"""Main Streamlit app for System Monitor Superhero."""
import streamlit as st
import time
import datetime

from config import DEFAULTS
from monitor import HistoryBuffer
import utils
import alerts
import ui

# --- initialize and seed history in session state ---
if "history" not in st.session_state:
    st.session_state.history = HistoryBuffer(maxlen=DEFAULTS["history_length"])
    # Seed a couple samples quickly to improve initial CPU readings
    st.session_state.history.add_sample()

# --- cache wrappers ---
@st.cache_data(ttl=3)
def get_cached_processes(n: int):
    return utils.get_top_processes(n)

ui.render_header()


# Sidebar controls
st.sidebar.title("Controls")
auto_refresh = st.sidebar.checkbox("⚡ Auto-refresh (2s)", value=False)
sample_now = st.sidebar.button("Sample now")

history_len = st.sidebar.slider("History length (samples)", min_value=30, max_value=2000, value=DEFAULTS["history_length"], step=10)
if history_len != st.session_state.history.maxlen:
    # replace buffer but preserve last sample if possible
    new_buf = HistoryBuffer(maxlen=history_len)
    # copy last sample if exists
    old = st.session_state.history.to_dict()
    if old["timestamps"]:
        new_buf.add_sample()
    st.session_state.history = new_buf

threshold_cpu = st.sidebar.slider("CPU alert (%)", min_value=10, max_value=100, value=DEFAULTS["cpu_alert_pct"], step=1)
threshold_mem = st.sidebar.slider("Memory alert (%)", min_value=10, max_value=100, value=DEFAULTS["memory_alert_pct"], step=1)
threshold_disk = st.sidebar.slider("Disk alert (%)", min_value=10, max_value=100, value=DEFAULTS["disk_alert_pct"], step=1)
threshold_net = st.sidebar.slider("Network alert (Mbps)", min_value=1, max_value=1000, value=int(DEFAULTS["network_alert_mbps"]), step=1)

# Update runtime thresholds (local override)
DEFAULTS["cpu_alert_pct"] = threshold_cpu
DEFAULTS["memory_alert_pct"] = threshold_mem
DEFAULTS["disk_alert_pct"] = threshold_disk
DEFAULTS["network_alert_mbps"] = float(threshold_net)

st.sidebar.markdown("---")
st.sidebar.caption("Sampling occurs once per app run. Click 'Sample now' or interact with the UI to create a new sample.")
st.sidebar.markdown("You can also use the 'Download history CSV' button below.")

# System Info Sidebar
sys_info = utils.get_system_detail()
if sys_info:
    with st.sidebar.expander("System Level Info"):
        st.write(f"**OS:** {sys_info.get('os')} {sys_info.get('release')}")
        st.write(f"**Machine:** {sys_info.get('machine')}")
        st.write(f"**Host:** {sys_info.get('hostname')}")
        boot_ts = sys_info.get('boot_time')
        if boot_ts:
            st.write(f"**Booted:** {datetime.datetime.fromtimestamp(boot_ts).strftime('%Y-%m-%d %H:%M')}")


# Add one sample per run (keeps behaviour simple and deterministic)
if sample_now:
    st.session_state.history.add_sample()
else:
    # also sample on every run to capture changes as user interacts
    st.session_state.history.add_sample()

# Prepare data for UI
history = st.session_state.history.to_dict()
latest = {
    "cpu": history["cpu"][-1] if history["cpu"] else 0.0,
    "memory": history["memory"][-1] if history["memory"] else 0.0,
    "disk": history["disk"][-1] if history["disk"] else 0.0,
}
batt = utils.get_battery_info()
if batt:
    latest["battery"] = batt


# Compute net Mbps from last sample (assume ~1s sample interval for delta -> Mbps)
if history["net_sent"]:
    latest["net_up_mbps"] = utils.bytes_to_mbps(history["net_sent"][-1], seconds=1.0)
    latest["net_down_mbps"] = utils.bytes_to_mbps(history["net_recv"][-1], seconds=1.0)
else:
    latest["net_up_mbps"] = 0.0
    latest["net_down_mbps"] = 0.0

# Health score and alerts
health_score = alerts.compute_health_score(history)
alert_list = alerts.analyze_latest(history)

# Layout: Metrics + timelines + processes + alerts
ui.render_metrics_row(latest, health_score)

col1, col2 = st.columns(2)
with col1:
    ui.plot_timeline("CPU %", history["timestamps"], history["cpu"], height=300)
    ui.plot_timeline("Memory %", history["timestamps"], history["memory"], height=260)
with col2:
    ui.plot_timeline("Disk %", history["timestamps"], history["disk"], height=220)
    st.subheader("Network (Mbps, recent sample deltas)")
    # network single-sample bar
    net_up = latest["net_up_mbps"]
    net_down = latest["net_down_mbps"]
    st.write(f"Upload: {net_up:.2f} Mbps — Download: {net_down:.2f} Mbps")

# Top processes + alerts
st.subheader("Process Monitor")
proc_filter = st.text_input("Filter processes by name", placeholder="e.g. chrome")
# Fetch a few more to ensure we have enough after filtering
raw_procs = get_cached_processes(n=30)
if proc_filter:
    filtered_procs = [p for p in raw_procs if proc_filter.lower() in p["name"].lower()]
else:
    filtered_procs = raw_procs

ui.render_top_processes(filtered_procs[:DEFAULTS["top_n_procs"]])

ui.render_alerts(alert_list)

st.markdown("---")
ui.download_history_csv(history)

st.caption("Built with psutil, Streamlit and Plotly — tweak thresholds in the sidebar or in config.py.")

if auto_refresh:
    time.sleep(2)
    st.rerun()

