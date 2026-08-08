from core.event_bus import EventBus

bus = EventBus()


def printer(event):

    print("Received:", event)


bus.subscribe("PERSON_ENTERED", printer)

bus.publish(

    "PERSON_ENTERED",

    {

        "person": 1

    }

)