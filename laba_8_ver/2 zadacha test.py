import pytest

from main import replace_all_ignore_case


def test_replace_all_ignore_case_replaces_different_cases():
    assert replace_all_ignore_case("Hello hello", "hello", "hi") == "hi hi"


def test_replace_all_ignore_case_returns_original_when_not_found():
    assert replace_all_ignore_case("abc", "z", "x") == "abc"


def test_replace_all_ignore_case_empty_source():
    assert replace_all_ignore_case("", "a", "b") == ""


def test_replace_all_ignore_case_replaces_each_occurrence():
    assert replace_all_ignore_case("aaa", "a", "bb") == "bbbbbb"


def test_replace_all_ignore_case_replacement_is_literal():
    assert replace_all_ignore_case("a a", "a", r"\1") == r"\1 \1"


def test_replace_all_ignore_case_empty_old_raises_value_error():
    with pytest.raises(ValueError):
        replace_all_ignore_case("abc", "", "x")
