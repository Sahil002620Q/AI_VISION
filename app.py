from camera.camera import Camera
from vision.vision import Vision
from observer.observer import Observer

import time

camera = Camera("http://192.168.1.65:8080/video")  #from http://192.168.1.67:8080/video to new

vision = Vision("qwen2.5vl:3b")

observer = Observer()

camera.start()

while True:

    frame = camera.get_latest_frame()

    if frame is None:

        time.sleep(1)

        continue

    camera.save(frame, "frames/latest.jpg")

    description = vision.describe("frames/latest.jpg")

    if observer.process(description):

        print("\n======================")

        print(description)

        print("======================")

    time.sleep(5)


# from camera.camera import Camera
# from vision.vision import Vision
# import time

# camera = Camera("http://192.168.1.67:8080/video")

# vision = Vision("qwen2.5vl:3b")

# camera.start()

# last_description = ""

# while True:

#     frame = camera.get_latest_frame()

#     if frame is None:

#         time.sleep(1)

#         continue

#     camera.save(frame, "frames/latest.jpg")

#     description = vision.describe("frames/latest.jpg")

#     if description != last_description:

#         print("\n" + "=" * 60)

#         print(description)

#         print("=" * 60)

#         last_description = description

#     time.sleep(5)



# from camera.camera import Camera
# import cv2

# camera = Camera("http://192.168.1.67:8080/video")

# camera.start()

# while True:

#     frame = camera.get_latest_frame()

#     if frame is not None:

#         cv2.imshow("Live Camera", frame)

#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         break

# camera.stop()

# cv2.destroyAllWindows()

# from camera.camera import Camera
# import time

# camera = Camera("http://192.168.1.67:8080/video")

# camera.connect()

# while True:

#     frame = camera.read()

#     if frame is None:

#         print("[APP] Camera Lost")

#         while not camera.reconnect():

#             print("[APP] Waiting 3 seconds...")

#             time.sleep(3)

#         print("[APP] Camera Recovered")

#         continue

#     print("Frame Received")

#     time.sleep(1)

# from camera.camera import Camera

# camera = Camera("http://192.168.1.67:8080/video")

# print(camera.url)
# print(camera.cap)
# print(camera.connected)



# import cv2
# import time

# from camera.camera import *
# from ai import *
# from config import *

# connect_camera(CAMERA_URL)

# while True:

#     frame = capture_frame()

#     if frame is None:

#         time.sleep(2)

#         connect_camera(CAMERA_URL)

#         continue

#     cv2.imwrite("frames/latest.jpg",frame)

#     result = describe("frames/latest.jpg")

#     if result:

#         print(result)

#     time.sleep(INTERVAL)