"""Only two sample lines and today. Never guess a missing line or period."""
from dataclasses import dataclass
import re

SAMPLES = {1: 2.8, 2: 3.1}
NAMES = {"1": 1, "one": 1, "2": 2, "two": 2}
QUERY = re.compile(
    r"(?:(?:what is|what's|show me|tell me|show) )?(?:the )?"
    r"(?:(?:scrap|waste) (?:rate|percentage)|material waste)"
    r"(?: (?:for|on))? line (one|two|1|2)(?: today)?"
)


@dataclass(frozen=True)
class Reply:
    text: str
    metadata: dict


def answer(question: str) -> Reply:
    normalized = " ".join(question.casefold().split()).rstrip("?.!")
    match = QUERY.fullmatch(normalized)
    if not match:
        return Reply("Try asking for today's scrap rate on Line 1 or Line 2.", {})
    line = NAMES[match[1]]
    value = SAMPLES[line]
    return Reply(
        f"Today's sample scrap rate for Line {line} is {value:.1f} percent.",
        {"measurement": {"metric": "scrap_rate", "line": line, "period": "today",
                         "value": value, "unit": "percent", "sample": True}},
    )
