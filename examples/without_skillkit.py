"""Comparable plain OVOS handler, deliberately excluded from plugin discovery."""
from ovos_workshop.skills import OVOSSkill

from thalovant_skill_scrap_rate.measurement import answer


class ScrapRateSkill(OVOSSkill):
    def initialize(self):
        self.register_entity_file("asset.entity")
        self.register_entity_file("period.entity")
        self.register_intent_file("kpi.scrap_rate.intent", self.handle_scrap)

    def handle_scrap(self, message):
        data = message.data
        alternatives = data.get("utterances") or []
        question = data.get("utterance") or (alternatives[0] if alternatives else "")
        reply = answer(question)
        self.speak(reply.text, meta=reply.metadata)
