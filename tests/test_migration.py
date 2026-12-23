"""Check the installed plugin, the port and a plain OVOS reference."""
from importlib.metadata import distribution
from importlib.resources import files
import unittest
from unittest.mock import Mock

from thalovant_skillkit.testing import message
from thalovant_skill_scrap_rate import ScrapRateSkill
from thalovant_skill_scrap_rate.measurement import answer
from examples.without_skillkit import ScrapRateSkill as PlainSkill


class TestMigration(unittest.TestCase):
    def test_discovery(self):
        package = distribution("thalovant-skill-scrap-rate")
        plugin, = [e for e in package.entry_points if e.group == "opm.skill"]
        self.assertIs(plugin.load(), ScrapRateSkill)

    def test_installed_resources(self):
        skill = Mock(spec=ScrapRateSkill)
        ScrapRateSkill.initialize(skill)
        locale = files("thalovant_skill_scrap_rate") / "locale" / "en-us"
        for call in skill.register_entity_file.call_args_list:
            self.assertTrue((locale / call.args[0]).is_file())
        skill.register_intent_file.assert_called_once_with("kpi.scrap_rate.intent", skill.handle_scrap)
        self.assertIn("{asset} {period}", (locale / "kpi.scrap_rate.intent").read_text())

    def test_before_and_after(self):
        for text, line, value in [
            ("What is the scrap rate for Line 1 today?", 1, 2.8),
            ("Waste rate on line TWO!", 2, 3.1),
            ("Scrap rate line one", 1, 2.8),
            ("Show me the scrap rate for Line 2", 2, 3.1),
        ]:
            with self.subTest(text=text):
                event = message(text, site_id=f"station-{line}")
                old = Mock(spec=PlainSkill)
                PlainSkill.handle_scrap(old, event)
                new = Mock(spec=ScrapRateSkill)
                new.utterance = ScrapRateSkill.utterance
                ScrapRateSkill.handle_scrap(new, event)
                new.speak_to.assert_called_once_with(
                    event, *old.speak.call_args.args, **old.speak.call_args.kwargs
                )
                self.assertIs(new.speak_to.call_args.args[0], event)
                self.assertEqual(new.speak_to.call_args.args[1],
                                 f"Today's sample scrap rate for Line {line} is {value} percent.")
                self.assertEqual(new.speak_to.call_args.kwargs["meta"]["measurement"],
                                 dict(metric="scrap_rate", line=line, period="today",
                                      value=value, unit="percent", sample=True))

    def test_alternative_utterances(self):
        event = message("unused")
        event.data = {"utterances": ["", "Scrap rate line 2"]}
        self.assertEqual(ScrapRateSkill.utterance(event), "Scrap rate line 2")

    def test_do_not_invent_measurements(self):
        for text in ("", "scrap rate", "scrap rate line 3", "scrap rate line 12",
                     "scrap rate line 2 yesterday", "scrap rate line 1 and line 2",
                     "stop line 1", "scrap rate line 1 then stop"):
            with self.subTest(text=text):
                reply = answer(text)
                self.assertEqual(reply.metadata, {})
                self.assertTrue(reply.text.startswith("Try asking"))


if __name__ == "__main__":
    unittest.main()
