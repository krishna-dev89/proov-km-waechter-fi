# test_wrench_server.py
from wrench_server import build_payload


def test_payload_headline_numbers_are_consistent():
    data = build_payload()
    s = data["summary"]
    assert s["cars"] == len(data["cars"]) == 120
    assert s["rule_flagged"] == sum(c["rule_flagged"] for c in data["cars"])
    # a car is never both rule-flagged and on the watch list
    assert not any(c["rule_flagged"] and c["watch"] for c in data["cars"])
    # cars are ranked by risk, highest first
    risks = [c["risk"] for c in data["cars"]]
    assert risks == sorted(risks, reverse=True)
