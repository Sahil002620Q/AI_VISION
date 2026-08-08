from vision.vision import Vision

vision = Vision("qwen2.5vl:3b")

result = vision.describe("frames/latest.jpg")

print(result)