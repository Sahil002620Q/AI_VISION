from vision.vision import Vision
from vision.enrichers import Enrichers
from vision.normalizer import Normalizer


class AIService:

    def __init__(self, model):

        self.vision = Vision(model)
        self.normalizer = Normalizer()
        self.enricher = Enrichers(model)

    def analyze(self, image_path):

        data = self.vision.extract(image_path)

        if data is None:
            return None

        return self.normalizer.normalize(data)

    def enrich(self, image_path, scene):

        result = {}

        if scene["people"] > 0:

            result["person"] = self.enricher.enrich_person(image_path)

        if len(scene["animals"]) > 0:

            result["animal"] = self.enricher.enrich_animal(image_path)

        return result