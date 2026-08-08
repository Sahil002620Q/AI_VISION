from vision.vision import Vision

vision = Vision("qwen2.5vl:3b")

data = vision.extract("frames/latest.jpg")

print(data)

print(type(data))