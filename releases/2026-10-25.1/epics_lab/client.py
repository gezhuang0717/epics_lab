from .catalogue import prefix, specs
from .ioc import configure_network
import threading
import time
from datetime import datetime


class Client:
    @staticmethod
    def validate_freshness(snapshot, now=None):
        """Reject frozen GOOD publication without changing the wire PV values."""
        now = time.time() if now is None else now
        for case_id, values in snapshot.items():
            if values.get("QUALITY") != "GOOD":
                continue
            stamp = values.get("TIMESTAMP")
            if not stamp:
                raise TimeoutError(f"Case {case_id}: GOOD sample has no source timestamp")
            try:
                age = max(0, now - datetime.fromisoformat(stamp.replace("Z", "+00:00")).timestamp())
            except (ValueError, TypeError) as error:
                raise TimeoutError(f"Case {case_id}: invalid source timestamp") from error
            if age > values.get("STALE:AFTER", 1.0):
                raise TimeoutError(f"Case {case_id}: source sample is {age:.2f}s old despite IOC GOOD; publication may have stalled")
        return snapshot

    def __init__(self, config):
        configure_network(config)
        from caproto.threading.client import Context
        self.context = Context()
        self.cache = {}

    def pv(self, name):
        if name not in self.cache:
            self.cache[name] = self.context.get_pvs(name)[0]
        result = self.cache[name]
        result.wait_for_connection(timeout=2)
        return result

    def read(self, case_id, suffix):
        response = self.pv(prefix(case_id) + suffix).read(timeout=2)
        return self.decode(case_id, suffix, response)

    @staticmethod
    def decode(case_id, suffix, response):
        values = response.data
        if specs(case_id)[suffix]["type"].endswith("array"):
            return values.tolist()
        value = values[0]
        return value.decode("ascii") if isinstance(value, bytes) else value.item() if hasattr(value, "item") else value

    def write(self, case_id, suffix, value):
        result = self.pv(prefix(case_id) + suffix).write(value, wait=True, timeout=2)
        if not result.status.success:
            raise ValueError(f"IOC rejected {suffix}: {result.status}")

    def snapshot(self, cases, cancelled=None):
        names = [prefix(case_id) + suffix for case_id in cases for suffix in specs(case_id)]
        missing = [name for name in names if name not in self.cache]
        if missing:
            self.cache.update(zip(missing, self.context.get_pvs(*missing)))
        if cancelled is None:
            responses = {}
            completed = threading.Event()
            callbacks = []
            for name in names:
                def callback(response, name=name):
                    responses[name] = response
                    if len(responses) == len(names):
                        completed.set()
                callbacks.append(callback)
                self.pv(name).read(wait=False, callback=callback, timeout=5)
            if not completed.wait(5):
                raise TimeoutError(f"Snapshot incomplete: {len(responses)} of {len(names)} PVs received")
            return self.validate_freshness({case_id: {suffix: self.decode(case_id, suffix, responses[prefix(case_id) + suffix]) for suffix in specs(case_id)} for case_id in cases})
        snapshot = {}
        for case_id in cases:
            snapshot[case_id] = {}
            for suffix in specs(case_id):
                if cancelled and cancelled():
                    raise RuntimeError("Snapshot cancelled")
                snapshot[case_id][suffix] = self.read(case_id, suffix)
        return self.validate_freshness(snapshot)

    def close(self):
        self.context.disconnect(wait=False)
