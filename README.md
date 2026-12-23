<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/thalovant/.github/main/profile/assets/thalovant-logo-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/thalovant/.github/main/profile/assets/thalovant-logo-light.png">
    <img src="https://raw.githubusercontent.com/thalovant/.github/main/profile/assets/thalovant-logo-light.png" alt="Thalovant" width="320">
  </picture>
</p>

# Port an AVAROS intent to SkillKit

[Français](docs/fr.md) · [Migration guide](docs/migration.md) · [Plain OVOS](examples/without_skillkit.py) · [With SkillKit](thalovant_skill_scrap_rate/__init__.py)

> **Operator** What is the scrap rate for Line 1 today?<br>
> **Assistant** Today's sample scrap rate for Line 1 is 2.8 percent.

Try changing “Line 1” to “Line 2”. The answer should change to **3.1 percent**. Ask for Line 12 and the handler should ask you to pick one of the two sample lines. An answer for Line 1 would be worse than no answer at all.

This example takes the [English scrap-rate intent from AVAROS](https://github.com/RaptorBlingx/AVAROS/blob/32ec489fdf0801250e69429e5a22f88fa91b4dc6/skill/locale/en-us/kpi.scrap_rate.intent) and shows one small change to the way a skill handles an OVOS message. It uses two fixed sample values. No factory connection, account or microphone is required.

## Try it locally

Use Python 3.11 and a fresh virtual environment. From a terminal on Linux or macOS, run

```sh
git clone https://github.com/thalovant/thalovant-skillkit-avaros-example.git
cd thalovant-skillkit-avaros-example
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install .
python examples/try_it.py "What is the scrap rate for Line 2 today?"
python -m unittest discover -s tests -v
```

The script calls the installed handler with a sample message and intercepts the speech request. It prints both the sentence and the data an application can display. It skips intent matching and audio playback. After editing the installed code, run `python -m pip install .` again.

## What changes?

```diff
-class ScrapRateSkill(OVOSSkill):
+class ScrapRateSkill(ThalovantSkill):
     ...
     def handle_scrap(self, message):
-        data = message.data
-        alternatives = data.get("utterances") or []
-        question = data.get("utterance") or (alternatives[0] if alternatives else "")
-        reply = answer(question)
-        self.speak(reply.text, meta=reply.metadata)
+        reply = answer(self.utterance(message))
+        self.speak_to(message, reply.text, meta=reply.metadata)
```

OVOS still matches the intent. SkillKit reads the question and uses the incoming message to address the reply. Both handlers call the [same measurement function](thalovant_skill_scrap_rate/measurement.py).

The plain handler is an educational comparison. The original AVAROS skill also resolves assets and periods, checks permissions, dispatches queries and records evidence. Keep those responsibilities when migrating a real deployment. [See exactly where the change fits](docs/migration.md).

## Resources

- [SkillKit source](https://github.com/thalovant/thalovant-skillkit) · [Tutorial](https://docs.thalovant.com/developers/skillkit-tutorial/) · [Runtime](https://docs.thalovant.com/developers/skillkit-runtime/) · [Capabilities](https://docs.thalovant.com/developers/skillkit-capabilities/)
- [AVAROS source](https://github.com/RaptorBlingx/AVAROS/tree/32ec489fdf0801250e69429e5a22f88fa91b4dc6) · [Attribution](NOTICE) · [Apache 2.0](LICENSE)

Independent teaching example. English utterances only. All measurements are synthetic.
