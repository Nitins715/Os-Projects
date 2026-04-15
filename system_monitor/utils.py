"""
utils.py
Helpers that wrap psutil and provide normalized outputs.
"""

import psutil
import platform
import time
from typing import Dict, List, Any


def get_cpu_percent(percpu: bool = False):
    """
    Return CPU utilization percentage.
    - percpu=False -> overall float
    - percpu=True -> list of floats per core
    Uses non-blocking psutil.cpu_percent(interval=None).
    """
    try:
        return psutil.cpu_percent(interval=None, percpu=percpu)
    except Exception:
        # If psutil fails for any reason, return a safe default
        return [0.0] if percpu else 0.0


def get_memory_info() -> Dict[str, Any]:
    """Return memory stats as a dict with total, available, used, percent."""
    try:
        m = psutil.virtual_memory()
        return {"total": m.total, "available": m.available, "used": m.used, "percent": m.percent}
    except Exception:
        return {"total": 0, "available": 0, "used": 0, "percent": 0.0}


def get_swap_info() -> Dict[str, Any]:
    try:
        s = psutil.swap_memory()
        return {"total": s.total, "used": s.used, "free": s.free, "percent": s.percent}
    except Exception:
        return {"total": 0, "used": 0, "free": 0, "percent": 0.0}


def get_disk_info(path: str = "/") -> Dict[str, Any]:
    """
    Return disk usage for 'path': total, used, free, percent.
    Default path is root; on Windows you can pass "C:\\".
    """
    try:
        d = psutil.disk_usage(path)
        return {"total": d.total, "used": d.used, "free": d.free, "percent": d.percent}
    except Exception:
        return {"total": 0, "used": 0, "free": 0, "percent": 0.0}


def get_network_io() -> Dict[str, int]:
    """
    Return global network counters (bytes_sent, bytes_recv) since boot.
    Caller should compute the delta between samples to get throughput.
    """
    try:
        n = psutil.net_io_counters()
        return {"bytes_sent": n.bytes_sent, "bytes_recv": n.bytes_recv}
    except Exception:
        return {"bytes_sent": 0, "bytes_recv": 0}


def bytes_to_mbps(byte_count: int, seconds: float = 1.0) -> float:
    """
    Convert bytes (over 'seconds' seconds) to megabits per second (Mbps).
    Note: uses 1,000,000 bits = 1 Megabit for simplicity.
    """
    if seconds <= 0:
        return 0.0
    bits = byte_count * 8
    mbits = bits / 1_000_000.0
    return mbits / seconds


def get_top_processes(n: int = 5) -> List[Dict[str, Any]]:
    """
    Return top `n` processes sorted primarily by cpu_percent, then memory_percent.
    Each entry: {'pid', 'name', 'cpu_percent', 'memory_percent'}
    """
    # Pre-poll to allow psutil to populate cpu_percent fields (non-blocking)
    for p in psutil.process_iter():
        try:
            p.cpu_percent(interval=None)
        except Exception:
            pass

    procs = []
    for p in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
        try:
            info = p.info
            procs.append({
                "pid": info.get("pid"),
                "name": info.get("name") or "<unknown>",
                "cpu_percent": float(info.get("cpu_percent") or 0.0),
                "memory_percent": float(info.get("memory_percent") or 0.0),
            })
        except Exception:
            continue

    procs.sort(key=lambda x: (-(x["cpu_percent"]), -(x["memory_percent"])))
    return procs[:n]


def get_battery_info() -> Dict[str, Any]:
    """
    Return battery status if available: percent, power_plugged, secsleft.
    """
    try:
        if not hasattr(psutil, "sensors_battery"):
            return {}
        batt = psutil.sensors_battery()
        if batt is None:
            return {}
        return {
            "percent": batt.percent,
            "power_plugged": batt.power_plugged,
            "secsleft": batt.secsleft
        }
    except Exception:
        return {}


def get_system_detail() -> Dict[str, Any]:
    """
    Return static system information (OS, hostname, etc).
    """
    try:
        return {
            "os": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "processor": platform.processor(),
            "hostname": platform.node(),
            "boot_time": psutil.boot_time()
        }
    except Exception:
        return {}

