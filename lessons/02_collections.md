# 레슨 2 — 리스트 · 튜플 · 딕셔너리 · 셋

C++ STL 과 대응시켜 보면 쉽다.

| 파이썬 | C++ 비슷한 것 | 특징 |
|--------|---------------|------|
| `list`  `[1, 2, 3]` | `std::vector` | 순서 O, 수정 O, 타입 섞기 가능 |
| `tuple` `(1, 2, 3)` | `std::tuple` / const 배열 | 순서 O, **수정 X** |
| `dict`  `{"a": 1}` | `std::unordered_map` | 키 → 값 |
| `set`   `{1, 2, 3}` | `std::unordered_set` | 중복 X, 순서 X |

## 1. 리스트

```python
nums = [3, 1, 4]
nums.append(1)        # push_back → [3, 1, 4, 1]
nums.insert(0, 9)     # [9, 3, 1, 4, 1]
nums.pop()            # 마지막 꺼내기 → 1
nums.remove(3)        # 값 3 을 하나 삭제
len(nums)             # size()
nums.sort()           # 제자리 정렬
sorted(nums)          # 정렬된 '새' 리스트 반환
nums.reverse()
4 in nums             # 포함 여부 (find 대신)
sum(nums), max(nums), min(nums)
```

### 슬라이싱 (레슨 1 문자열과 동일)

```python
a = [0, 1, 2, 3, 4, 5]
a[1:4]    # [1, 2, 3]
a[:3]     # [0, 1, 2]
a[3:]     # [3, 4, 5]
a[::2]    # [0, 2, 4]
a[::-1]   # 뒤집기
```

### ⚠️ 복사 함정

```python
a = [1, 2, 3]
b = a          # 복사가 아니라 '같은 리스트를 가리킴' (C++ 참조처럼)
b.append(4)
print(a)       # [1, 2, 3, 4]  ← a 도 바뀜!

c = a.copy()   # 진짜 복사 (또는 a[:] , list(a))
```

파이썬 변수는 전부 **객체를 가리키는 이름표**라고 생각하자.

## 2. 튜플과 언패킹

```python
point = (3, 4)
x, y = point          # 언패킹
a, b = b, a           # swap 이 한 줄!
first, *rest = [1, 2, 3, 4]   # first=1, rest=[2,3,4]
```

## 3. 딕셔너리

```python
ages = {"철수": 20, "영희": 22}
ages["민수"] = 19          # 추가
ages["철수"] += 1           # 수정
ages.get("없는이름", 0)      # 없으면 기본값 0 (ages["없는이름"] 은 KeyError)
"영희" in ages              # 키 존재 확인
del ages["민수"]

for name, age in ages.items():
    print(name, age)

ages.keys(), ages.values()
```

빈도 세기는 정말 자주 나온다:

```python
count = {}
for ch in "banana":
    count[ch] = count.get(ch, 0) + 1
# {'b': 1, 'a': 3, 'n': 2}
```

## 4. 셋

```python
s = {1, 2, 3}
s.add(4)
s & {3, 4, 5}   # 교집합 {3, 4}
s | {9}         # 합집합
s - {1}         # 차집합
set([1, 1, 2])  # 중복 제거 → {1, 2}
```

빈 셋은 `set()`. (`{}` 는 빈 딕셔너리!)

## 5. 컴프리헨션 ⭐ (파이썬다운 코드의 핵심)

C++ 스타일:

```python
squares = []
for x in range(10):
    if x % 2 == 0:
        squares.append(x * x)
```

파이썬 스타일:

```python
squares = [x * x for x in range(10) if x % 2 == 0]
```

딕셔너리·셋도 된다:

```python
lengths = {word: len(word) for word in ["hi", "hello"]}   # {'hi': 2, 'hello': 5}
unique_lens = {len(w) for w in ["a", "bb", "cc"]}           # {1, 2}
```

너무 길어지면 그냥 for 문을 쓰는 게 낫다. 한 줄에 읽히는 정도까지만.

## 6. 유용한 내장 함수

```python
zip([1, 2, 3], ["a", "b", "c"])     # (1,'a'), (2,'b'), (3,'c') 짝짓기
enumerate(["a", "b"])               # (0,'a'), (1,'b')
sorted(words, key=len)              # 길이 기준 정렬
sorted(words, key=len, reverse=True)
any(x > 0 for x in nums)            # 하나라도 참?
all(x > 0 for x in nums)            # 전부 참?
```

---

## ✏️ 연습문제

```bash
pytest tests/test_ex02.py -v
```

가능하면 컴프리헨션을 써보자. 풀고 나면 리뷰에서 더 짧게 쓰는 법을 알려줄게.
