"""레슨 2 연습문제 — 컬렉션과 컴프리헨션

채점: pytest tests/test_ex02.py -v
"""


# 문제 1. 짝수만 제곱
# 리스트에서 짝수만 골라 제곱한 리스트. 예) [1,2,3,4] → [4, 16]
# 컴프리헨션 한 줄로 도전!
def even_squares(nums):
    pass  # TODO


# 문제 2. 글자 빈도
# 문자열의 각 글자가 몇 번 나오는지 딕셔너리로. 공백은 세지 않는다.
# 예) char_count("aab") → {"a": 2, "b": 1}
def char_count(s):
    pass  # TODO


# 문제 3. 중복 제거 (순서 유지)
# 처음 등장한 순서를 유지하며 중복 제거. 예) [3,1,3,2,1] → [3,1,2]
# 주의: list(set(...)) 은 순서가 보장되지 않는다.
def dedupe(items):
    pass  # TODO


# 문제 4. 두 리스트로 딕셔너리 만들기
# 예) make_dict(["a","b"], [1,2]) → {"a": 1, "b": 2}
# 힌트: zip
def make_dict(keys, values):
    pass  # TODO


# 문제 5. 공통 원소
# 두 리스트에 모두 있는 원소를 '오름차순 정렬된 리스트'로. 중복 없이.
# 예) common([1,2,2,3], [2,3,4]) → [2, 3]
def common(a, b):
    pass  # TODO


# 문제 6. 가장 긴 단어
# 문장에서 가장 긴 단어를 반환. 길이가 같으면 먼저 나온 것.
# 예) longest_word("I love python so much") → "python"
# 힌트: split(), max(..., key=len)
def longest_word(sentence):
    pass  # TODO


# 문제 7. 성적 평균
# {"이름": [점수들]} 딕셔너리를 받아 {"이름": 평균} 딕셔너리로. 평균은 소수 둘째 자리 반올림.
# 예) {"철수": [80, 90]} → {"철수": 85.0}
# 힌트: round(x, 2), 딕셔너리 컴프리헨션
def averages(scores):
    pass  # TODO


# 문제 8. 행렬 전치
# 2차원 리스트를 전치. 예) [[1,2,3],[4,5,6]] → [[1,4],[2,5],[3,6]]
# 도전: zip(*matrix) 를 써보면 한 줄!
def transpose(matrix):
    pass  # TODO
