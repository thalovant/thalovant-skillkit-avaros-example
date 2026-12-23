"""Run the handler offline and show what it hands to OVOS."""
import sys
from unittest.mock import Mock

from thalovant_skillkit.testing import message
from thalovant_skill_scrap_rate import ScrapRateSkill

question = " ".join(sys.argv[1:]) or "What is the scrap rate for Line 1 today?"
request = message(question, site_id="demo", lang="en-US")
skill = Mock(spec=ScrapRateSkill)
skill.utterance = ScrapRateSkill.utterance
ScrapRateSkill.handle_scrap(skill, request)
print(skill.speak_to.call_args.args[1])
print(skill.speak_to.call_args.kwargs["meta"])
