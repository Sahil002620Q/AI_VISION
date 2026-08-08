# from camera.camera import Camera
# from vision.vision import Vision
# from observer.observer import Observer

# import time

# camera = Camera("http://192.168.1.65:8080/video")  #from http://192.168.1.67:8080/video to new

# vision = Vision("qwen2.5vl:3b")

# observer = Observer()

# camera.start()

# while True:

#     frame = camera.get_latest_frame()

#     if frame is None:

#         time.sleep(1)

#         continue

#     camera.save(frame, "frames/latest.jpg")

#     description = vision.describe("frames/latest.jpg")

#     if observer.process(description):

#         print("\n======================")

#         print(description)

#         print("======================")

#     time.sleep(5)



from engine.engine import Engine

engine = Engine()

engine.run()
