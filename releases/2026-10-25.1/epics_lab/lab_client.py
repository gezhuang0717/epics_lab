"""Small family-aware CA client; no kit catalogue or hardware endpoints."""
import threading
import time
from .ioc import configure_network
from .lab_models import FAMILIES, PREFIX, SPECS

class LabClient:
    def __init__(self, config):
        configure_network(config)
        from caproto.threading.client import Context
        self.context = Context()
        names = [PREFIX + family + ":" + suffix for family in FAMILIES for suffix in SPECS[family]]
        self.cache = dict(zip(names, self.context.get_pvs(*names)))
        self._condition = threading.Condition()
        self._responses, self._subscriptions, self._heartbeat_received = {}, [], {}
        self._stale_after = max(1.5, 3 * config["stale_after"])
        for name, pv in self.cache.items():
            def updated(subscription, response, name=name):
                with self._condition:
                    self._responses[name] = response
                    if name.endswith(":HEARTBEAT"):
                        self._heartbeat_received[name] = time.monotonic()
                    self._condition.notify_all()
            subscription = pv.subscribe()
            token = subscription.add_callback(updated)
            self._subscriptions.append((subscription, token, updated))

    def pv(self, family, suffix, timeout=3.):
        if family not in SPECS or suffix not in SPECS[family]:
            raise ValueError("Unknown laboratory PV")
        result = self.cache[PREFIX + family + ":" + suffix]
        result.wait_for_connection(timeout=timeout)
        return result

    @staticmethod
    def decode(response):
        value = response.data[0]
        return value.decode("ascii") if isinstance(value, bytes) else value.item() if hasattr(value, "item") else value

    def read(self, family, suffix):
        return self.decode(self.pv(family, suffix).read(timeout=5.))

    def write(self, family, suffix, value):
        response = self.pv(family, suffix).write(value, wait=True, timeout=5.)
        if not response.status.success:
            raise ValueError(f"IOC rejected {family}:{suffix}: {response.status}")

    def snapshot(self, cancelled=lambda: False):
        # Monitor once per PV instead of issuing 62 new requests every UI poll.
        deadline = time.monotonic() + 6.
        with self._condition:
            while True:
                if cancelled():
                    raise RuntimeError("Snapshot cancelled")
                connected = all(pv.channel_ready.is_set() for pv in self.cache.values())
                if connected and len(self._responses) == len(self.cache):
                    responses = dict(self._responses)
                    break
                if time.monotonic() >= deadline:
                    raise TimeoutError(f"LAB monitors unavailable: {len(self._responses)}/{len(self.cache)} values; connected={connected}")
                self._condition.wait(.03)
            heartbeats = dict(self._heartbeat_received)
        values = {family: {suffix: self.decode(responses[PREFIX + family + ":" + suffix]) for suffix in SPECS[family]} for family in FAMILIES}
        for family, fields in values.items():
            if fields["FAULT:MODE"] == 0 and fields["QUALITY"] == "GOOD" and time.monotonic() - heartbeats[PREFIX + family + ":HEARTBEAT"] > self._stale_after:
                raise TimeoutError(f"LAB {family} source heartbeat stopped; cached values are not fresh")
        return values

    def close(self):
        try:
            for subscription, token, _ in self._subscriptions:
                subscription.remove_callback(token)
        finally:
            self.context.disconnect(wait=False)
