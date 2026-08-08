class Observer:

    def __init__(self):

        self.previous = ""

    def changed(self, current):

        if current != self.previous:

            self.previous = current

            return True

        return False