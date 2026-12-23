# Moving one measurement at a time

[Example](../README.md) · [Guide en français](fr.md)

Start with a read-only question whose answer you can check independently. On a shift change, “What is the scrap rate for Line 2 today?” has three parts worth preserving — the metric, the line and the time window. Getting any of them wrong can still produce a very convincing sentence.

## 1. Find the boundary in AVAROS

| Existing code at revision 32ec489 | Keep this behaviour |
| --- | --- |
| [Intent registration](https://github.com/RaptorBlingx/AVAROS/blob/32ec489fdf0801250e69429e5a22f88fa91b4dc6/skill/__init__.py#L237) | Register only the intents the current profile permits. |
| [KPI handler](https://github.com/RaptorBlingx/AVAROS/blob/32ec489fdf0801250e69429e5a22f88fa91b4dc6/skill/__init__.py#L353) | Resolve the metric and handle unsupported questions before calling an adapter. |
| [Query and response](https://github.com/RaptorBlingx/AVAROS/blob/32ec489fdf0801250e69429e5a22f88fa91b4dc6/skill/_metric_handlers.py#L458) | Resolve the asset and period, query the dispatcher, format the value and preserve evidence and dialogue state. |

The small example replaces the entire query path with [two fixed values](../thalovant_skill_scrap_rate/measurement.py) so you can run it offline. It adds two explicit period patterns to the original English intent. Its handler accepts a narrower set of phrases than the intent can match. Broad or incomplete requests return guidance. The displayed sentence is in English.

## 2. Change the message handling

Compare [the reference](../examples/without_skillkit.py) with [the installed plugin](../thalovant_skill_scrap_rate/__init__.py). The reference illustrates the handler and is excluded from plugin discovery. Only the SkillKit class is registered in [pyproject.toml](../pyproject.toml).

Use `self.utterance(message)` to read the question. Keep your current validation and dispatcher. At the point where you speak, pass the original message to `self.speak_to`. For example, inside an existing AVAROS handler that has already resolved the metric, asset and period, the essential calls look like this.

```python
result = self.dispatcher.get_kpi(metric=metric, asset_id=asset, period=period)
headline = self.response_builder.format_kpi_result(result)
self.speak_to(message, headline, meta={
    "avaros_response": build_response_metadata(headline, result),
})
remember_kpi_result(self, message, result)
```

This excerpt needs the existing AVAROS services and imports. Keep the surrounding error handling, audit logging, activation checks and access controls. If your plugin relies on fallback handling or multiple base classes, review their lifecycle before changing inheritance. Preserve the existing metadata format for clients that already consume it. The standalone example uses its own small `measurement` field.

## 3. Check the change before rollout

1. Run the [tests](../tests/test_migration.py). Compare text, units, line, period and metadata. Verify the reply receives the incoming message.
2. Build a wheel with `python -m pip wheel --no-deps . -w dist`. Test it in an isolated OVOS environment with the intended SkillKit version. Keep a rollback wheel. Only load one handler for the same intent at a time.
3. Ask about Line 1 and Line 2 from separate clients. Verify the answer returns to the right session. Try an unknown line and an unsupported date. Check that neither produces a measurement.
4. Reconnect your existing read-only adapter in a test environment. Check access denial, missing samples, timeouts and time-zone boundaries against known records. Keep credentials outside the package.
5. Measure the first request separately from repeated requests. Use identical questions, data and client settings on both builds. Check the answers before comparing median and slowest responses.

For the rest of the APIs, see [SkillKit runtime](https://docs.thalovant.com/developers/skillkit-runtime/) and [capabilities](https://docs.thalovant.com/developers/skillkit-capabilities/).

## What we checked

We installed the standalone example wheel in a clean test runtime with SkillKit 0.43.1, OVOS Core and a local HiveMind listener. We removed the larger AVAROS plugin first. A Python client sent each question through the listener, so these checks included intent matching. All five replies came from the sample skill.

| Question | Observed result |
| --- | --- |
| What is the scrap rate for Line 1 today? | Line 1, 2.8 percent |
| What is the scrap rate for Line 2 today? | Line 2, 3.1 percent |
| Scrap rate line one | Line 1, 2.8 percent |
| Scrap rate line two | Line 2, 3.1 percent |
| What is the scrap rate? | Asked the operator to specify Line 1 or Line 2 |

The repository tests are smaller. They run offline after installation and intercept the speech request. We also ran them with Python 3.11 and SkillKit 0.44.0. The fixed values here are for checking the migration only.
