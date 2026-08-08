import ollama


class Vision:

    def __init__(self, model):

        self.model = model

        print(f"[VISION] Using model : {model}")


    def describe(self, image_path):

        prompt = """
    You are an AI security assistant.

    Describe the current scene briefly.

    Mention:
    - People
    - Animals
    - Vehicles
    - Open or closed doors
    - Important objects

    Ignore:
    - Wall colors
    - Camera quality
    - Small lighting changes

    Maximum 50 words.
    """

        try:

            response = ollama.chat(

                model=self.model,

                messages=[

                    {
                        "role": "user",
                        "content": prompt,
                        "images": [image_path]
                    }

                ]

            )

            return response["message"]["content"]

        except Exception as e:

            print(e)

            return None

#     def describe(self, image_path):

#         try:

#             response = ollama.chat(

#                 model=self.model,

#                 messages=[

#                     {

#                         "role": "user",

#                         "content": """
# You are an AI home assistant.

# Rules:

# 1. Describe only important things.
# 2. Ignore wall colors unless relevant.
# 3. Ignore lighting changes.
# 4. Ignore camera noise.
# 5. Mention people, animals and vehicles.
# 6. Mention opened or closed doors.
# 7. Mention objects that appeared or disappeared.
# 8. Keep the answer under 80 words.
# 9. Do not repeat obvious details.
# """,

#                         "images": [image_path]

#                     }

#                 ]

#             )

#             return response["message"]["content"]

#         except Exception as e:

#             print("[VISION] Error")

#             print(e)

#             return None