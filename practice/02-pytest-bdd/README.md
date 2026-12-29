# 실습 02. 테스트를 문장으로 쓰기 (pytest-bdd)

- **날짜**: 2026-12-29
- **도구**: Python, pytest-bdd, Playwright
- **대상**: [Sauce Demo](https://www.saucedemo.com) 연습 쇼핑몰
- **블로그**: [테스트를 한글 문장으로 써 봤다](https://judeinit.github.io/posts/pytest-bdd/)

## 계기

[토스인컴의 E2E 자동화 글](https://judeinit.github.io/posts/toss-income-e2e/)에서 시나리오를 문장으로 먼저 쓰고 코드로 옮긴다는 내용을 읽고, 직접 해 봤습니다.

## 해 본 것

로그인, 장바구니, 결제 시나리오를 한글 문장으로 쓰고 코드와 연결했습니다. 테스트는 9개입니다.

```gherkin
시나리오: 상품을 담으면 개수가 표시된다
  만약 "Sauce Labs Backpack"을 장바구니에 담으면
  그러면 장바구니 개수가 1개로 표시된다
```

| 위치 | 내용 |
|---|---|
| `features/` | 사람이 읽는 시나리오 |
| `tests/conftest.py` | 문장과 코드를 연결 |
| `pages/` | 화면 조작 |

## 실행 방법

```bash
cd practice/02-pytest-bdd
pip install -r requirements.txt
python -m playwright install chromium

python -m pytest -v
python -m pytest -v --sauce-user problem_user   # 버그가 있는 계정 (실패하는 것이 정상)
```

## 막힌 점과 해결

- **빈 값을 못 받음**: `parsers.parse`의 `{이름}`은 빈 문자열과 맞지 않아, 해당 문장은 `parsers.re`로 바꿨습니다.
- **실패한 문장이 원인과 달랐음**: 배송 정보에서 생긴 문제가 "주문을 확정하면"에서 드러났습니다. 중간에 "주문 확인 화면이 나온다"를 넣어 바로 멈추게 했습니다.
- **문장이 조금만 달라도 연결이 끊김**: "장바구니"를 "카트"로 바꾸면 `StepDefinitionNotFoundError`가 납니다. 같은 뜻은 같은 표현으로 씁니다.
