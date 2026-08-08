import ollama
import json
import re

class Vision:

    def __init__(self, model):

        self.model = model

        print(f"[VISION] Using model : {model}")


    def describe(self, image_path):

        prompt = """
You are an intelligent AI home assistant.

Analyze ONE image and return ONLY valid JSON.

Schema:

{
  "scene": {
    "people": {
      "count": 0,
      "details": []
    },

    "animals": {
      "count": 0,
      "details": []
    },

    "objects": [],

    "doors": "open|closed|unknown",

    "lights": "on|off|unknown",

    "activities": []
  }
}

Rules:

For each person include if visible:

{
    "id":1,
    "gender":"male/female/unknown",
    "age_group":"child/adult/elderly/unknown",
    "clothes":"brief description",
    "activity":"standing/sitting/walking/etc",
    "emotion":"happy/calm/angry/focused/unknown"
}

For each animal include:

{
    "type":"cat/dog/bird/etc",
    "color":"",
    "size":"small/medium/large",
    "activity":"",
    "emotion":""
}

Objects should contain only important objects.

Ignore walls.

Ignore floor.

Ignore ceiling.

Return ONLY JSON.

No markdown.

No explanation.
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

    def extract(self, image_path):

        prompt = """
    Return ONLY valid JSON.

    Schema:

    {
        "people": number,
        "animals": [],
        "objects": [],
        "activities": [],
        "doors": "",
        "lights": ""
    }

    Do not explain anything.
    """

        try:

            response = ollama.chat(

                model=self.model,

                messages=[

                    {

                        "role":"user",

                        "content":prompt,

                        "images":[image_path]

                    }

                ]

            )

            raw = response["message"]["content"]

            cleaned = self.clean_json(raw)

            return json.loads(cleaned)

        except Exception as e:

            print("[VISION]", e)

            return None
    # def extract(self, image_path):

    #     prompt = """
    # Return ONLY valid JSON.

    # Schema:

    # {
    #     "people": number,
    #     "animals": [],
    #     "objects": [],
    #     "activities": [],
    #     "doors": "",
    #     "lights": ""
    # }

    # Rules:

    # - Return ONLY JSON.
    # - No explanation.
    # - No markdown.
    # - Count only visible people.
    # - Objects should be simple words.
    # """

    #     try:

    #         response = ollama.chat(

    #             model=self.model,

    #             messages=[

    #                 {
    #                     "role": "user",
    #                     "content": prompt,
    #                     "images": [image_path]
    #                 }

    #             ]

    #         )

    #         content = response["message"]["content"]

    #         print("\n========== RAW RESPONSE ==========\n")
    #         print(content)
    #         print("\n==================================\n")

    #         return content

    #     except Exception as e:

    #         print("[VISION]", e)

    #         return None

    def clean_json(self, text):

        text = text.strip()

        text = re.sub(r"^```json\s*", "", text)

        text = re.sub(r"^```", "", text)

        text = re.sub(r"```$", "", text)

        return text.strip()

        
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