"""Bounded background command journal shared by the virtual IOCs."""
import json
import queue
import threading

class CommandJournal:
    """Bounded background journal: filesystem latency must not block CA STOP."""
    def __init__(self, path):
        self.pending, self.error = queue.Queue(maxsize=4096), None
        self.path = path
        self.thread = threading.Thread(target=self._write, name="epics-command-journal", daemon=True)
        self.thread.start()

    def healthy(self):
        if self.error:
            raise RuntimeError("Command journal failed: " + self.error)
        if self.pending.full():
            raise RuntimeError("Command journal full; stop simulation")

    def append(self, row):
        self.healthy()
        self.pending.put_nowait(json.dumps(row, allow_nan=False) + "\n")

    def _write(self):
        try:
            with self.path.open("a") as stream:
                stopping = False
                while not stopping:
                    line = self.pending.get()
                    if line is None:
                        break
                    lines = [line]
                    while len(lines) < 200:
                        try:
                            line = self.pending.get_nowait()
                        except queue.Empty:
                            break
                        if line is None:
                            stopping = True; break
                        lines.append(line)
                    stream.writelines(lines); stream.flush()
        except Exception as error:
            self.error = str(error)[:100]

    def close(self):
        try:
            self.pending.put(None, timeout=1)
        except queue.Full:
            self.error = "Journal queue full at shutdown"
        self.thread.join(timeout=5)
        if self.thread.is_alive():
            self.error = "Journal did not flush within 5 seconds"

