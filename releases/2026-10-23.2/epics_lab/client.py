from .catalogue import prefix, specs
from .ioc import configure_network
import threading


class Client:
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
            return {case_id: {suffix: self.decode(case_id, suffix, responses[prefix(case_id) + suffix]) for suffix in specs(case_id)} for case_id in cases}
        snapshot = {}
        for case_id in cases:
            snapshot[case_id] = {}
            for suffix in specs(case_id):
                if cancelled and cancelled():
                    raise RuntimeError("Snapshot cancelled")
                snapshot[case_id][suffix] = self.read(case_id, suffix)
        return snapshot

    def close(self):
        self.context.disconnect(wait=False)
