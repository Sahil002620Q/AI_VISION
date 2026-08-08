from core.base_module import BaseModule


class Memory(BaseModule):

    def __init__(self):

        super().__init__("Memory")

        self.events = []

    # def __init__(self):

    #     self.events = []

    def on_event(self, event):

        self.events.append(event)

        print("[MEMORY] Event Saved")

    def latest(self):

        if not self.events:
            return None

        return self.events[-1]

    def get_all(self):

        return self.events

    def clear(self):

        self.events.clear()

    def size(self):

        return len(self.events)