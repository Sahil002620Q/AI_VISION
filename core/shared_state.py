import threading


class SharedState:

    def __init__(self):

        self.lock = threading.Lock()

        self.latest_frame = None

        self.latest_event = None


state = SharedState()