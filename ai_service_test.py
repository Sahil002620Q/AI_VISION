from vision.ai_service import AIService

ai = AIService("qwen2.5vl:3b")

scene = ai.analyze("frames/latest.jpg")

print(scene)

print()

extra = ai.enrich("frames/latest.jpg", scene)

print(extra)