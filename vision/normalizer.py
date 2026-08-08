class Normalizer:

    def normalize(self, data):

        if data is None:

            return None

        normalized = {}

        normalized["people"] = data.get("people", 0)

        normalized["animals"] = data.get("animals", [])

        normalized["objects"] = data.get("objects", [])

        door = data.get("doors", "").strip().lower()

        if door in ["open", "closed"]:

            normalized["doors"] = door

        else:

            normalized["doors"] = "unknown"

        light = data.get("lights", "").strip().lower()

        if light in ["on", "off"]:

            normalized["lights"] = light

        else:

            normalized["lights"] = "unknown"

        normalized["activities"] = data.get("activities", [])

        return normalized