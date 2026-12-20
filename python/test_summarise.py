"""A test that calls the model through summarise().

Record it once on your machine, into a group:
    AGENT_DEV_LABS_GROUP=examples AGENT_DEV_LABS_MODE=capture python -m pytest

Then replay only that group, as CI does. A call with no recording in the group
fails with an error naming it, and does not go to the provider:
    npx agentdevlabs replay --group examples -- python -m pytest
"""

from summarise import summarise

TICKET = "I was charged twice for my March invoice. Please refund one of the charges."


def test_summary_mentions_the_double_charge():
    summary = summarise(TICKET).lower()

    assert "charge" in summary or "refund" in summary
