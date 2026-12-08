# python-study 🐍

C++을 조금 배운 상태에서 시작하는 파이썬 공부 저장소.

## 진행 방식

1. `lessons/` 의 레슨을 읽는다 (C++과 뭐가 다른지 위주)
2. `exercises/` 의 문제 파일에서 `TODO` 부분을 채운다
3. 테스트로 채점한다
4. 커밋 & 푸시 → Claude에게 "리뷰해줘" 라고 하면 코드 리뷰

## 준비

```bash
python --version        # 3.10 이상이면 OK
pip install pytest
```

## 채점하기

```bash
py -m pytest tests/test_ex01.py -v     # 레슨 1 문제만
py -m pytest                           # 전부
```

> Windows 에서는 `python` 대신 `py` 를 쓴다. (`python` 은 Microsoft Store 바로가기가 가로챔)
> VS Code 왼쪽 **Testing** 탭(플라스크 아이콘)에서 ▶ 눌러도 된다.

초록색 `PASSED` 가 뜨면 정답, 빨간색 `FAILED` 면 아래 메시지를 읽어보기.

## 커리큘럼

| # | 레슨 | 연습문제 | 상태 |
|---|------|----------|------|
| 1 | [기초 문법: C++ → 파이썬](lessons/01_basics.md) | `exercises/ex01_basics.py` | ⬜ |
| 2 | [리스트·딕셔너리·컴프리헨션](lessons/02_collections.md) | `exercises/ex02_collections.py` | ⬜ |
| 3 | 함수 심화 (기본값, `*args`, 람다) | 예정 | ⬜ |
| 4 | 클래스와 `self` | 예정 | ⬜ |
| 5 | 파일 입출력과 예외 처리 | 예정 | ⬜ |
| 6 | 모듈과 표준 라이브러리 | 예정 | ⬜ |

## 프로젝트

| # | 프로젝트 | 필요한 레슨 |
|---|----------|-------------|
| 1 | [숫자 야구](projects/01_number_baseball/README.md) | 1, 2 |

끝낸 항목은 표의 ⬜ 를 ✅ 로 바꿔두자.
