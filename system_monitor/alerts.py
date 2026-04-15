"""
alerts.py
Simple threshold-based alert engine. Returns alert dicts for the UI to render.
"""

from typing import List, Dict
from config import DEFAULTS
import utils


def analyze_latest(history: Dict) -> List[Dict]:
    """
    Given a history dict (as returned by HistoryBuffer.to_dict),
    inspect the latest sample and return a list of alert dicts.

    Each alert dict: {'type', 'level', 'value', 'msg'}
    """
    alerts = []
    try:
        cpu = history["cpu"][-1]
        mem = history["memory"][-1]
        disk = history["disk"][-1]
        net_sent = history["net_sent"][-1]
        net_recv = history["net_recv"][-1]
    except Exception:
        return alerts

    if cpu >= DEFAULTS["cpu_alert_pct"]:
        alerts.append({"type": "CPU", "level": "critical", "value": cpu, "msg": f"CPU usage {cpu:.0f}% >= {DEFAULTS['cpu_alert_pct']}%"})

    if mem >= DEFAULTS["memory_alert_pct"]:
        alerts.append({"type": "Memory", "level": "critical", "value": mem, "msg": f"Memory usage {mem:.0f}% >= {DEFAULTS['memory_alert_pct']}%"})

    if disk >= DEFAULTS["disk_alert_pct"]:
        alerts.append({"type": "Disk", "level": "critical", "value": disk, "msg": f"Disk usage {disk:.0f}% >= {DEFAULTS['disk_alert_pct']}%"})

    # Convert bytes delta to Mbps assuming ~1 second sampling window (informational)
    up_mbps = utils.bytes_to_mbps(net_sent, seconds=1.0)
    down_mbps = utils.bytes_to_mbps(net_recv, seconds=1.0)
    if up_mbps >= DEFAULTS["network_alert_mbps"]:
        alerts.append({"type": "Network", "level": "warning", "value": up_mbps, "msg": f"High upload {up_mbps:.1f} Mbps"})

    if down_mbps >= DEFAULTS["network_alert_mbps"]:
        alerts.append({"type": "Network", "level": "warning", "value": down_mbps, "msg": f"High download {down_mbps:.1f} Mbps"})

    return alerts


def compute_health_score(history: Dict) -> float:
    """
    Compute a simple health score (0..100). Higher is healthier.
    Combines inverse of CPU, Memory and Disk usages.
    """
    try:
        cpu = history["cpu"][-1]
        mem = history["memory"][-1]
        disk = history["disk"][-1]
    except Exception:
        return 100.0

    # clamp between 0..100
    cpu = min(max(cpu, 0.0), 100.0)
    mem = min(max(mem, 0.0), 100.0)
    disk = min(max(disk, 0.0), 100.0)

    # weight CPU 40%, Memory 40%, Disk 20%
    score = (100 - cpu) * 0.4 + (100 - mem) * 0.4 + (100 - disk) * 0.2
    return round(score, 1)