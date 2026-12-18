"""Tests for the one-line excuse entry."""

from main import ENTRY


def test_length_within_limit():
    assert 1 <= len(ENTRY) <= 160


def test_single_line_and_nonempty():
    assert ENTRY.strip()
    assert "\n" not in ENTRY


def test_mentions_being_late():
    assert "late" in ENTRY.lower()


if __name__ == "__main__":
    test_length_within_limit()
    test_single_line_and_nonempty()
    test_mentions_being_late()
    print("all tests passed:", len(ENTRY), "characters")
