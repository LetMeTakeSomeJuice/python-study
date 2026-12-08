# 레슨 1 — 기초 문법: C++ → 파이썬

C++을 알면 개념은 이미 거의 다 안다. 문법만 갈아끼우면 된다.

## 1. Hello World

```cpp
#include <iostream>
int main() {
    std::cout << "Hello" << std::endl;
    return 0;
}
```

```python
print("Hello")
```

- `main()` 필요 없음. 파일 위에서부터 그냥 실행된다.
- 세미콜론 없음.
- 실행: `python hello.py` (컴파일 단계 없음)

## 2. 변수와 타입

```python
age = 20          # int
height = 175.5    # float
name = "철수"     # str  (' ' 와 " " 둘 다 OK)
is_student = True # bool (대문자 T/F!)
nothing = None    # C++의 nullptr 비슷한 것
```

- **타입 선언 안 함.** 값이 타입을 가진다 (동적 타이핑).
- 같은 변수에 다른 타입을 넣어도 된다 (하지만 하지 말자).
- `type(age)` 로 타입 확인.
- int 는 **크기 제한이 없다.** `2 ** 100` 도 오버플로 없이 계산됨.

타입 힌트를 붙일 수도 있다 (실행에는 영향 없음, 가독성용):

```python
age: int = 20
```

## 3. 연산자 — 헷갈리는 것만

| C++ | 파이썬 | 비고 |
|-----|--------|------|
| `7 / 2` → `3` | `7 / 2` → `3.5` | **`/` 는 항상 실수 나눗셈** |
| `7 / 2` (정수) | `7 // 2` → `3` | 정수 나눗셈은 `//` |
| `pow(2, 10)` | `2 ** 10` | 거듭제곱 |
| `&&` `\|\|` `!` | `and` `or` `not` | 영어 단어 |
| `i++` | `i += 1` | `++` 없음! |
| `a < b && b < c` | `a < b < c` | 연쇄 비교 가능 |

## 4. 입출력

```python
name = input("이름: ")         # 항상 str 로 들어온다
age = int(input("나이: "))     # 숫자가 필요하면 변환

print("안녕", name)            # 공백으로 이어서 출력
print(f"{name}은 {age}살")     # f-string ← 이걸 제일 많이 씀
print(f"{3.14159:.2f}")        # 소수점 2자리 → 3.14
```

## 5. 들여쓰기 = 중괄호

**파이썬은 `{}` 대신 들여쓰기(공백 4칸)로 블록을 나눈다.** 들여쓰기가 틀리면 에러.

```python
if score >= 90:
    grade = "A"
elif score >= 80:       # else if 가 아니라 elif
    grade = "B"
else:
    grade = "C"
```

- 조건에 괄호 불필요, 끝에 `:` 필수.
- `switch` 대신 `match` 문이 있지만 (3.10+), 보통은 `if/elif` 로 충분.

## 6. 반복문

C++의 `for (int i = 0; i < 5; i++)` 는:

```python
for i in range(5):          # 0,1,2,3,4
    print(i)

for i in range(2, 10, 3):   # 2,5,8   (시작, 끝(미포함), 간격)
    print(i)
```

파이썬 `for` 는 **"모음 안의 원소를 하나씩 꺼내기"** 다 (C++의 range-based for).

```python
for ch in "hello":
    print(ch)

fruits = ["사과", "배", "귤"]
for i, fruit in enumerate(fruits):   # 인덱스도 필요할 때
    print(i, fruit)
```

`while` 은 C++과 같다. `break`, `continue` 도 같다.

```python
n = 10
while n > 0:
    n -= 3
```

## 7. 함수

```python
def add(a, b):
    return a + b

def greet(name="손님"):      # 기본값
    return f"안녕하세요, {name}님"

print(add(2, 3))     # 5
print(greet())       # 안녕하세요, 손님님
```

- 반환 타입, 매개변수 타입 선언 없음.
- 여러 값 반환 가능: `return q, r` → `a, b = divmod_like(7, 2)`

## 8. 문자열 기본기

```python
s = "Hello, World"
len(s)            # 12
s[0]              # 'H'
s[-1]             # 'd'  ← 음수 인덱스는 뒤에서부터
s[0:5]            # 'Hello'  (슬라이싱, 끝 미포함)
s.upper()         # 'HELLO, WORLD'
s.split(", ")     # ['Hello', 'World']
"-".join(["a", "b", "c"])   # 'a-b-c'
"World" in s      # True
```

문자열은 **수정 불가(immutable)**. `s[0] = 'h'` 는 에러 → 새 문자열을 만들어야 한다.

---

## ✏️ 연습문제

`exercises/ex01_basics.py` 를 열어 `TODO` 를 채우고:

```bash
pytest tests/test_ex01.py -v
```
