"""A single read-only AVAROS intent on OVOS, using Thalovant SkillKit."""
from thalovant_skillkit.skill import ThalovantSkill

from .measurement import answer


class ScrapRateSkill(ThalovantSkill):
    def initialize(self):
        self.register_entity_file("asset.entity")
        self.register_entity_file("period.entity")
        self.register_intent_file("kpi.scrap_rate.intent", self.handle_scrap)

    def handle_scrap(self, message):
        reply = answer(self.utterance(message))
        self.speak_to(message, reply.text, meta=reply.metadata)
