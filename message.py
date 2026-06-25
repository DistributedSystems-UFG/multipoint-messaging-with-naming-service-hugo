import time
from datetime import datetime, timezone


class Message:
    def __init__(self, content, author):
        self.content = content
        self.author = author  # (ipaddr, port) tuple
        self.timestamp = time.time()

    def __repr__(self):
        ts = datetime.fromtimestamp(self.timestamp, tz=timezone.utc).strftime("%d/%b/%Y %H:%M:%S")
        return f"[{ts}] [{self.author}] {self.content}"