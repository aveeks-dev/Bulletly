from collections import Counter
from dataclasses import dataclass, asdict
from typing import List, Dict, Any

from .utils import extract_numeric_claims

@dataclass
class BulletFeedback:
    original: str
    verdict: str  # 'good' or 'needs_improvement'
    feedback: str
    clarifying_questions: List[str]
    suggestions: List[str]
    metadata: Dict[str, Any]

    def to_dict(self):
        return asdict(self)


def validate_feedback(obj: BulletFeedback, n_expected: int, keep_metrics: bool, original_has_numbers: bool) -> None:
    assert isinstance(obj.original, str)
    assert obj.verdict in ("good", "needs_improvement")
    assert isinstance(obj.feedback, str)
    assert isinstance(obj.clarifying_questions, list)
    assert isinstance(obj.suggestions, list)
    assert len(obj.suggestions) <= n_expected
    if keep_metrics:
        expected = Counter(extract_numeric_claims(obj.original)) if original_has_numbers else Counter()
        for suggestion in obj.suggestions:
            assert Counter(extract_numeric_claims(suggestion)) == expected, "A suggestion changed numeric claims"
