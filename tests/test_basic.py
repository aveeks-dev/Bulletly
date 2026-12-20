import importlib
import json
import re
from bulletly import assess_bullet


def test_assess_and_suggest_for_general_bullet():
    res = assess_bullet("Implemented robust data validation pipeline", dry_run=True)
    # This is considered incomplete (missing measurable outcome), so we expect suggestions
    assert res.verdict == "needs_improvement"
    assert len(res.suggestions) >= 1


def test_needs_improvement_and_no_invented_numbers():
    res = assess_bullet("Improved ETL reliability by standardizing schemas", dry_run=True)
    assert res.verdict == "needs_improvement"
    # ensure no numbers were invented
    for s in res.suggestions:
        assert not re.search(r"\d", s), "No digits should be present when original had none"


def test_json_output_valid():
    res = assess_bullet("Built API for ingestion", dry_run=True)
    j = json.dumps(res.to_dict())
    obj = json.loads(j)
    assert obj["original"], "original must exist"
    assert isinstance(obj["suggestions"], list)


def test_dry_run_never_adds_a_percentage_to_existing_counts():
    result = assess_bullet("Implemented robust ETL for 10M records", dry_run=True)
    assert result.suggestions == ["Implemented ETL for 10M records"]
    assert not any("%" in text for text in result.suggestions)


def test_groq_variants_preserve_every_numeric_claim(monkeypatch):
    main = importlib.import_module("bulletly.main")

    content = {"variants": [
        {"text": "Processed 10M records and cut costs 30%"},
        {"text": "Processed 10 records in batch"},
        {"text": "Processed records in batch"},
        {"text": "Processed 10M records using an ETL pipeline"},
    ]}
    monkeypatch.setattr(main, "call_groq_api", lambda *args: json.dumps(content))
    result = assess_bullet("Implemented robust ETL for 10M records")
    assert result.suggestions == ["Processed 10M records using an ETL pipeline"]


def test_percentages_are_not_equated_with_counts_and_malformed_api_falls_back(monkeypatch):
    main = importlib.import_module("bulletly.main")

    monkeypatch.setattr(main, "call_groq_api", lambda *args: json.dumps({"variants": [
        {"text": "Processed 20% of records"},
        {"text": ["Processed 20 records"]},
    ]}))
    result = assess_bullet("Implemented robust ETL for 20 records")
    assert result.suggestions == ["Implemented ETL for 20 records"]
