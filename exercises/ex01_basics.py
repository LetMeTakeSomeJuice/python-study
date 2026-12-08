"""레슨 1 연습문제 — 기초 문법

각 함수의 `pass` 를 지우고 직접 구현하세요.
채점: pytest tests/test_ex01.py -v
"""


# 문제 1. 학점 계산
# 점수(0~100)를 받아 90 이상 "A", 80 이상 "B", 70 이상 "C", 나머지 "F" 를 반환.
def grade(score):
    pass  # TODO


# 문제 2. FizzBuzz
# 1부터 n까지의 문자열 리스트를 반환.
# 3의 배수는 "Fizz", 5의 배수는 "Buzz", 15의 배수는 "FizzBuzz", 나머지는 숫자를 문자열로.
# 예) fizzbuzz(5) → ["1", "2", "Fizz", "4", "Buzz"]
def fizzbuzz(n):
    pass  # TODO


# 문제 3. 자릿수 합
# 0 이상의 정수 n의 각 자릿수를 더한 값. 예) digit_sum(1234) → 10
# 힌트: 방법 두 가지 — % 와 // 로 C++처럼, 또는 str(n) 으로 바꿔서.
def digit_sum(n):
    pass  # TODO


# 문제 4. 몫과 나머지
# a를 b로 나눈 (몫, 나머지)를 튜플로 반환. 예) quot_rem(17, 5) → (3, 2)
# 주의: / 가 아니라 // 를 써야 한다.
def quot_rem(a, b):
    pass  # TODO


# 문제 5. 회문 판별
# 문자열이 앞뒤로 똑같으면 True. 대소문자와 공백은 무시.
# 예) is_palindrome("Race car") → True
# 힌트: s[::-1] 은 뒤집힌 문자열.
def is_palindrome(s):
    pass  # TODO


# 문제 6. 이름표 만들기
# 이름과 나이를 받아 "철수 (20세)" 형식의 문자열 반환. f-string 사용!
def name_tag(name, age):
    pass  # TODO


# 문제 7. 소수 판별
# n이 소수면 True. (n < 2 는 False)
def is_prime(n):
    pass  # TODO
