"""
monitor.py
HistoryBuffer: rolling sample buffer and simple helpers to convert to DataFrame-friendly structures.
"""

import time
from collections import deque
from typing import Any, Dict, List
import utils
from config import DEFAULTS


class HistoryBuffer:
    """
    Rolling history buffer that stores recent samples for CPU, memory, disk and network deltas.

    Usage:
        hb = HistoryBuffer(maxlen=DEFAULTS["history_length"])
        hb.add_sample()
        history_dict = hb.to_dict()
    """

    def __init__(self, maxlen: int = None):
        self.maxlen = maxlen or DEFAULTS["history_length"]
        self.timestamps = deque(maxlen=self.maxlen)
        self.cpu = deque(maxlen=self.maxlen)       # overall CPU %
        self.percpu = deque(maxlen=self.maxlen)    # per-core tuples
        self.memory = deque(maxlen=self.maxlen)    # memory %
        self.disk = deque(maxlen=self.maxlen)      # disk %
        self.net_sent = deque(maxlen=self.maxlen)  # bytes sent in sample interval
        self.net_recv = deque(maxlen=self.maxlen)  # bytes recv in sample interval
        self._last_net = None

    def add_sample(self) -> None:
        """Take one sample and append to buffers."""
        ts = time.time()
        cpu = utils.get_cpu_percent(percpu=False)
        percpu = utils.get_cpu_percent(percpu=True)
        mem = utils.get_memory_info()
        disk = utils.get_disk_info()
        net = utils.get_network_io()

        # compute net deltas (bytes) since last sample
        if self._last_net is None:
            sent_delta = 0
            recv_delta = 0
        else:
            sent_delta = max(0, net["bytes_sent"] - self._last_net["bytes_sent"])
            recv_delta = max(0, net["bytes_recv"] - self._last_net["bytes_recv"])

        self._last_net = net

        self.timestamps.append(ts)
        self.cpu.append(float(cpu))
        # store as tuple so deque stores it consistently
        try:
            self.percpu.append(tuple(percpu))
        except Exception:
            # if single value was returned, wrap it
            self.percpu.append((percpu,))
        self.memory.append(float(mem.get("percent", 0.0)))
        self.disk.append(float(disk.get("percent", 0.0)))
        self.net_sent.append(int(sent_delta))
        self.net_recv.append(int(recv_delta))

    def to_dict(self) -> Dict[str, List[Any]]:
        """Return a plain dict view of the stored history (lists)."""
        return {
            "timestamps": list(self.timestamps),
            "cpu": list(self.cpu),
            "percpu": [list(x) for x in list(self.percpu)],
            "memory": list(self.memory),
            "disk": list(self.disk),
            "net_sent": list(self.net_sent),
            "net_recv": list(self.net_recv),
        }
