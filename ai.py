import ollama

def describe(image):

    try:

        response = ollama.chat(
            model="qwen2.5vl:3b",
            messages=[
                {
                    "role":"user",
                    "content":"Describe only meaningful changes in the scene.",
                    "images":[image]
                }
            ]
        )

        return response["message"]["content"]

    except Exception as e:

        print("[AI] Offline")
        print(e)

        return None