# 실습 01. Selenium 테스트를 Playwright로 옮기기

- **날짜**: 2026-12-16
- **도구**: Python, pytest, Playwright (pytest-playwright)
- **대상**: [Sauce Demo](https://www.saucedemo.com) 연습 쇼핑몰
- **원본**: [qa-automation-project](https://github.com/judeinit/qa-automation-project)의 Selenium UI 테스트 6개
- **블로그**: [Selenium으로 짠 테스트를 Playwright로 옮겨 봤다](https://judeinit.github.io/posts/selenium-to-playwright/)

## 계기

QA 엔지니어 채용 공고에서 Playwright가 자주 보였고, Selenium으로 짠 테스트에서 **"기다리기" 코드와 Chrome 설정 때문에 고생한 경험**이 있어서 같은 테스트를 Playwright로 옮겨 비교해 보기로 했습니다.

## 해 본 것

같은 시나리오 6개를 Page Object Model 구조 그대로 Playwright로 다시 작성했습니다.

| 테스트 | 내용 |
|---|---|
| test_login_success | 정상 로그인 |
| test_login_wrong_password | 잘못된 비밀번호 오류 메시지 |
| test_login_empty_username | 아이디 미입력 오류 메시지 |
| test_product_count | 상품 6개 표시 |
| test_add_to_cart | 장바구니 담기 |
| test_remove_from_cart | 장바구니에서 빼기 |

## 비교 결과

| 항목 | Selenium | Playwright |
|---|---|---|
| 6개 실행 시간 (GitHub Actions) | 약 15.7초 | 약 3.1초 |
| 장바구니 빼기 테스트 | 약 11초 | 약 0.4초 |
| 기다리기 코드 | `WebDriverWait` 직접 작성 | 없음 (클릭·검증이 알아서 기다림) |
| Chrome 비밀번호 경고 대응 | 브라우저 설정 직접 끄기 필요 | 필요 없었음 |
| 실패 시 스크린샷 | conftest에 훅 직접 작성 | 옵션 하나 (`--screenshot only-on-failure`) |
| 실패 기록 | 스크린샷 + HTML | **trace** (클릭 단계별 화면·네트워크 기록) |
| 코드 줄 수 (pages + tests + conftest) | 180줄 | 111줄 |

### 장바구니 빼기 테스트가 11초나 걸린 이유

Selenium 버전은 드라이버에 **암묵적 대기(implicit wait) 5초**를 걸어 두었습니다.
`find_elements`는 요소를 하나도 못 찾으면 5초를 꽉 채워 기다린 뒤 빈 목록을 돌려줍니다.
"상품이 사라졌는지" 확인하는 코드가 바로 이 경우라서, **확인할 때마다 5초씩** 기다렸습니다.

Playwright의 `expect(...).to_have_count(0)`은 조건이 맞는 순간 바로 끝나기 때문에 0.4초면 충분했습니다.

## 실행 방법

```bash
cd practice/01-selenium-to-playwright
pip install -r requirements.txt
python -m playwright install chromium

python -m pytest -v               # 헤드리스로 실행
python -m pytest -v --headed      # 브라우저 창을 띄워서 실행
```

실패하면 `test-results/`에 스크린샷과 trace가 남습니다. trace는 아래 명령으로 열 수 있습니다.

```bash
python -m playwright show-trace test-results/<테스트 폴더>/trace.zip
```

## 막힌 점과 해결

- **로컬에서 사이트 접속이 안 됨**: 로컬 환경의 HTTPS 인증서(프록시) 문제로 로컬 실행이 막혀서, GitHub Actions에서 실행해 결과를 확인했습니다.
- **비교를 공정하게 하기**: Playwright의 `call` 시간에는 로그인 픽스처(setup) 시간이 빠져 있어서, 전체 실행 시간과 테스트별 setup·call 시간을 함께 봤습니다.
