import ollama


class Enrichers:

    def __init__(self, model):

        self.model = model


    def ask(self, image_path, prompt):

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

            print("[ENRICHER]", e)

            return None
        
    def enrich_person(self, image_path):

        prompt = """
    You are an AI home assistant.

    Look at the image.

    If NO person is visible,

    return exactly:

    NO_PERSON

    Otherwise describe ONLY the visible person.

    Mention:

    - clothing
    - posture
    - activity
    - emotion

    Maximum 40 words.

    Do not describe the room.

    Do not describe furniture.

    Do not mention objects unless the person is interacting with them.
    """

        return self.ask(image_path, prompt)

    def enrich_animal(self, image_path):

        prompt = """
    You are an AI home assistant.

    Look at the image.

    If NO animal is visible,

    return exactly:

    NO_ANIMAL

    Otherwise describe ONLY the visible animal.

    Mention:

    - species
    - color
    - approximate size
    - activity
    - behavior

    Maximum 40 words.

    Do not describe the room.

    Return only the description.
    """

        return self.ask(image_path, prompt)