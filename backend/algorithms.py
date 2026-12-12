
import threading


class FixedWindowCounter:
    def __init__(self, limit, window):
        self.limit = limit
        self.window = window
        self.clients = {}
        self.lock = threading.Lock()

    def allow_request(self, client, timestamp):
        with self.lock:
            window_id = int(timestamp // self.window)

            if client not in self.clients:
                self.clients[client] = [window_id, 0]

            current_window, count = self.clients[client]

            if current_window != window_id:
                count = 0
                current_window = window_id

            if count < self.limit:
                count += 1
                self.clients[client] = [current_window, count]
                return True

            self.clients[client] = [current_window, count]
            return False


class SlidingWindowCounter:
    def __init__(self, limit, window):
        self.limit = limit
        self.window = window
        self.clients = {}
        self.lock = threading.Lock()

    def allow_request(self, client, timestamp):
        with self.lock:
            current_window = int(timestamp // self.window)

            if client not in self.clients:
                self.clients[client] = [current_window, 0, 0]

            previous_window, previous_count, current_count = self.clients[client]

            if current_window != previous_window:
                if current_window == previous_window + 1:
                    previous_count = current_count
                else:
                    previous_count = 0

                current_count = 0
                previous_window = current_window

            elapsed = timestamp % self.window
            estimated_count = (
                previous_count * (1 - elapsed / self.window)
                + current_count
            )

            if estimated_count < self.limit:
                current_count += 1
                self.clients[client] = [
                    previous_window, previous_count, current_count
                ]
                return True

            self.clients[client] = [
                previous_window, previous_count, current_count
            ]
            return False


class TokenBucket:
    def __init__(self, capacity, refill_rate):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.clients = {}
        self.lock = threading.Lock()

    def allow_request(self, client, timestamp):
        with self.lock:
            if client not in self.clients:
                self.clients[client] = [self.capacity, timestamp]

            tokens, last_time = self.clients[client]

            elapsed = max(0, timestamp - last_time)
            tokens = min(
                self.capacity,
                tokens + elapsed * self.refill_rate
            )

            if tokens >= 1:
                tokens -= 1
                self.clients[client] = [tokens, timestamp]
                return True

            self.clients[client] = [tokens, timestamp]
            return False
