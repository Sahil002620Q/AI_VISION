import cv2
import threading
import time

class Camera:

    def __init__(self, url):

        self.url = url

        self.cap = None

        self.connected = False

        self.latest_frame = None

        self.frame_count = 0

        self.running = False

        self.thread = None

    def connect(self):

        print("[CAMERA] Connecting...")

        self.cap = cv2.VideoCapture(self.url)

        if self.cap.isOpened():

            self.connected = True

            print("[CAMERA] Connected")

            return True

        self.connected = False

        print("[CAMERA] Failed")

        return False

    def disconnect(self):

        if self.cap is not None:

            self.cap.release()

            self.cap = None

        self.connected = False

        print("[CAMERA] Disconnected")

    def read(self):

        if not self.connected:

            print("[CAMERA] Camera not connected")
            return None

        ret, frame = self.cap.read()

        if not ret:

            print("[CAMERA] Failed to read frame")

            return None

        return frame

    def save(self, frame, path):

        if frame is None:

            print("[CAMERA] Nothing to save")

            return False

        success = cv2.imwrite(path, frame)

        if success:

            print(f"[CAMERA] Saved -> {path}")

        else:

            print("[CAMERA] Save failed")

        return success
#
    def status(self):

        return {
            "connected": self.connected,
            "url": self.url
        }

    def reconnect(self):

        print("[CAMERA] Reconnecting...")

        self.disconnect()

        return self.connect()
    

    def _capture_loop(self):

        while self.running:

            if not self.connected:

                if not self.reconnect():

                    time.sleep(2)

                    continue

            frame = self.read()

            if frame is None:

                self.connected = False

                continue

            self.latest_frame = frame

            self.frame_count += 1


    def start(self):

        if self.running:

            return

        self.running = True

        self.connect()

        self.thread = threading.Thread(
            target=self._capture_loop,
            daemon=True
        )

        self.thread.start()

        print("[CAMERA] Service Started")

    def stop(self):

        self.running = False

        if self.thread:

            self.thread.join()

        self.disconnect()

        print("[CAMERA] Service Stopped")

    def get_latest_frame(self):

        return self.latest_frame

    def get_jpeg(self):

        frame = self.get_latest_frame()

        if frame is None:
            return None

        success, buffer = cv2.imencode(".jpg", frame)

        if not success:
            return None

        return buffer.tobytes()





# import cv2

# cap = None

# def connect_camera(url):
#     global cap

#     if cap is not None:
#         cap.release()

#     cap = cv2.VideoCapture(url)

#     if not cap.isOpened():
#         print("[CAMERA] Offline")
#         return False

#     print("[CAMERA] Connected")
#     return True


# def capture_frame():

#     global cap

#     if cap is None:
#         return None

#     ret, frame = cap.read()

#     if not ret:
#         print("[CAMERA] Frame not received")
#         return None

#     return frame