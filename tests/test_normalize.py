from wrongl.core.normalize import normalize_arabic


def test_arabic_to_persian():
    assert normalize_arabic("يك") == "یک"
    assert normalize_arabic("ة") == "ه"