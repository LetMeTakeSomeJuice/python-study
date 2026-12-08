from exercises.ex02_collections import (
    averages,
    char_count,
    common,
    dedupe,
    even_squares,
    longest_word,
    make_dict,
    transpose,
)


def test_even_squares():
    assert even_squares([1, 2, 3, 4]) == [4, 16]
    assert even_squares([1, 3, 5]) == []
    assert even_squares([]) == []
    assert even_squares([0, -2]) == [0, 4]


def test_char_count():
    assert char_count("aab") == {"a": 2, "b": 1}
    assert char_count("a b a") == {"a": 2, "b": 1}
    assert char_count("") == {}


def test_dedupe():
    assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert dedupe(["b", "a", "b"]) == ["b", "a"]
    assert dedupe([]) == []


def test_make_dict():
    assert make_dict(["a", "b"], [1, 2]) == {"a": 1, "b": 2}
    assert make_dict([], []) == {}


def test_common():
    assert common([1, 2, 2, 3], [2, 3, 4]) == [2, 3]
    assert common([5, 1], [1, 5]) == [1, 5]
    assert common([1], [2]) == []


def test_longest_word():
    assert longest_word("I love python so much") == "python"
    assert longest_word("aa bb c") == "aa"


def test_averages():
    assert averages({"철수": [80, 90]}) == {"철수": 85.0}
    assert averages({"a": [1, 2, 2], "b": [100]}) == {"a": 1.67, "b": 100.0}


def test_transpose():
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert transpose([[1]]) == [[1]]
