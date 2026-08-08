class Observer:

    def __init__(self):

        self.last_description = ""

    def process(self, description):

        if description is None:

            return False

        if description == self.last_description:

            return False

        self.last_description = description

        return True


# class Observer:

#     def __init__(self):

#         self.previous = ""

#     def changed(self, current):

#         if current != self.previous:

#             self.previous = current

#             return True

#         return False