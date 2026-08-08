from core.shared_camera import camera
from vision.vision import Vision
from vision.enrichers import Enrichers
from vision.normalizer import Normalizer
from observer.observer import Observer
from memory.memory import Memory
from core.event_bus import EventBus
from config import CAMERA_URL, VISION_MODEL, ANALYSIS_INTERVAL
from database.database import Database
from core.shared_state import state
import time


class Engine:

    def __init__(self):

        self.bus = EventBus()

        self.camera = camera

        self.vision = Vision(VISION_MODEL)

        self.normalizer = Normalizer()

        self.enricher = Enrichers(VISION_MODEL)

        self.observer = Observer()

        self.memory = Memory()

        self.database = Database()

        self.bus.subscribe("EVENT", self.memory.on_event)
        self.bus.subscribe("EVENT", self.database.on_event)

    def start(self):

        self.camera.start()

        self.memory.start()

        self.database.connect()

        print("[ENGINE] Started")

    def stop(self):

        self.camera.stop()

        self.memory.stop()

        self.database.disconnect()

        print("[ENGINE] Stopped")

    def run(self):

        self.start()

        try:

            while True:

                frame = self.camera.get_latest_frame()
                
                with state.lock:

                    state.latest_frame = frame

                if frame is None:

                    time.sleep(1)

                    continue

                self.camera.save(frame, "frames/latest.jpg")

                print("\n[ENGINE] Calling Vision")

                data = self.vision.extract("frames/latest.jpg")
                if data is not None:

                    data = self.normalizer.normalize(data)

                print("[ENGINE] Vision Returned")

                print(data)

            #

                if data is None:

                    continue


                # print("\n[ENGINE] Calling Observer")   --for debugging

                events = self.observer.compare(data)
                
                # print("[ENGINE] Observer Returned")

                
                print("\n========== AI JSON ==========")
                print(data)
                print("=============================")

                print("Events:", events)

                for event in events:

                    print("\n[ENGINE] Processing Event:", event["type"]) #tmp

                    if event["type"] in ["SYSTEM_STARTED", "PERSON_ENTERED"]:

                        print("[ENGINE] Calling Enricher...")

                        description = self.enricher.enrich_person(

                            "frames/latest.jpg"

                        ) 


                        print("[ENGINE] Enricher Returned")

                        print("\n========== PERSON ENRICHMENT ==========")
                        print(description)
                        print("=======================================\n")


                        event.setdefault("ai", {})
                        event["ai"]["description"] = description

                    # ---------------- Animal ----------------
                        

                    if len(data["animals"]) > 0:
                    
                        animal = self.enricher.enrich_animal(
                            "frames/latest.jpg"
                        )

                        print("\n========== ANIMAL ENRICHMENT ==========")
                        print(animal)
                        print("=======================================\n")

                        event.setdefault("ai", {})
                        event["ai"]["animal"] = animal

                    self.bus.publish("EVENT", event)

                    print(event)

                time.sleep(ANALYSIS_INTERVAL)

        except KeyboardInterrupt:

            print("\nStopping Engine...")

        finally:

            self.stop()

