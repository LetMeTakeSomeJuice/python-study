from exercises.ex01_basics import (
    digit_sum,
    fizzbuzz,
    grade,
    is_palindrome,
    is_prime,
    name_tag,
    quot_rem,
)


def test_grade():
    assert grade(100) == "A"
    assert grade(90) == "A"
    assert grade(89) == "B"
    assert grade(80) == "B"
    assert grade(75) == "C"
    assert grade(69) == "F"
    assert grade(0) == "F"


def test_fizzbuzz():
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    result = fizzbuzz(15)
    assert len(result) == 15
    assert result[14] == "FizzBuzz"
    assert result[8] == "Fizz"
    assert result[9] == "Buzz"
    assert fizzbuzz(0) == []


def test_digit_sum():
    assert digit_sum(0) == 0
    assert digit_sum(7) == 7
    assert digit_sum(1234) == 10
    assert digit_sum(99999) == 45


def test_quot_rem():
    assert quot_rem(17, 5) == (3, 2)
    assert quot_rem(10, 2) == (5, 0)
    assert quot_rem(3, 7) == (0, 3)


def test_is_palindrome():
    assert is_palindrome("level") is True
    assert is_palindrome("Race car") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("") is True


def test_name_tag():
    assert name_tag("철수", 20) == "철수 (20세)"
    assert name_tag("Juice", 7) == "Juice (7세)"


def test_is_prime():
    primes = [2, 3, 5, 7, 11, 13, 97]
    non_primes = [-5, 0, 1, 4, 9, 15, 100]
    for p in primes:
        assert is_prime(p) is True, f"{p} 는 소수"
    for n in non_primes:
        assert is_prime(n) is False, f"{n} 는 소수가 아님"
