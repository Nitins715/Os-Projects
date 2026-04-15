"""
Default configuration and user-editable settings.
"""

DEFAULTS = {
    "sample_interval": 1.0,        # seconds between samples if you implement timed sampling
    "history_length": 180,         # how many samples to keep for timelines
    "cpu_alert_pct": 85,           # percent CPU to trigger alert
    "memory_alert_pct": 85,        # percent Memory to trigger alert
    "disk_alert_pct": 90,          # percent Disk usage to trigger alert
    "network_alert_mbps": 50.0,    # Mbps threshold for network alert
    "top_n_procs": 6,              # number of top processes to display
}
