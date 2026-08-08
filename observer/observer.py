from datetime import datetime


class Observer:

    def __init__(self):

        self.previous = None

    def create_event(self, event_type, details=None):

        return {

            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

            "type": event_type,

            "details": details or {}

        }

    def compare(self, current):

        events = []

        if self.previous is None:

            self.previous = current

            return [self.create_event("SYSTEM_STARTED")]

        old_people = self.previous.get("people", 0)
        new_people = current.get("people", 0)

        if new_people > old_people:

            events.append(

                self.create_event(

                    "PERSON_ENTERED",

                    {

                        "previous": old_people,

                        "current": new_people

                    }

                )

            )

        elif new_people < old_people:

            events.append(

                self.create_event(

                    "PERSON_LEFT",

                    {

                        "previous": old_people,

                        "current": new_people

                    }

                )

            )

        if current.get("lights") != self.previous.get("lights"):

            events.append(

                self.create_event(

                    "LIGHT_CHANGED",

                    {

                        "previous": self.previous.get("lights"),

                        "current": current.get("lights")

                    }

                )

            )

        if current.get("doors") != self.previous.get("doors"):

            events.append(

                self.create_event(

                    "DOOR_CHANGED",

                    {

                        "previous": self.previous.get("doors"),

                        "current": current.get("doors")

                    }

                )

            )

        self.previous = current

        return events

# class Observer:

#     def __init__(self):

#         self.previous = None

#     def compare(self, current):

#         events = []

#         if self.previous is None:

#             self.previous = current

#             return ["SYSTEM_STARTED"]

#         # ---------- People ----------

#         old_people = self.previous.get("people",0)

#         new_people = current.get("people",0)

#         if new_people > old_people:

#             events.append("PERSON_ENTERED")

#         elif new_people < old_people:

#             events.append("PERSON_LEFT")

#         # ---------- Lights ----------

#         if current.get("lights") != self.previous.get("lights"):

#             events.append(
#                 f'LIGHTS_{current.get("lights").upper()}'
#             )

#         # ---------- Doors ----------

#         if current.get("doors") != self.previous.get("doors"):

#             events.append(
#                 f'DOOR_{current.get("doors").upper()}'
#             )

#         self.previous = current

#         return events


# class Observer:

#     def __init__(self):

#         self.last_description = ""

#     def process(self, description):

#         if description is None:

#             return False

#         if description == self.last_description:

#             return False

#         self.last_description = description

#         return True

