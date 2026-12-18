import hashlib
import os

TEXT = (
    "AlibiIn3 turns a panicked late morning into one sendable, boss-proof "
    "excuse in three seconds: \"My cat unionised overnight and my alarm "
    "clock joined the picket line.\"\n"
    "- Pick the culprit: traffic, toddler, train, or plumbing\n"
    "- Set the tone: sheepish, plausible, or shameless\n"
    "- Copy straight to Slack, Teams, or text\n"
    "- Alibi diary keeps tomorrow's story consistent\n"
    "- Boss filter hides excuses your manager already heard\n"
    "Download AlibiIn3 and arrive late like you meant it."
)


EXPECTED_BYTES = 469
EXPECTED_SHA256 = "46fe66f4c82c2a670acd393f86fc764aec679c17f86db23ac2a438c782f6ac88"


def main():
    data = TEXT.encode("utf-8")
    assert 1 <= len(TEXT) <= 500
    assert len(data) == EXPECTED_BYTES
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
