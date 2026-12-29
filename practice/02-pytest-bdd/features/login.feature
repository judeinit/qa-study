# language: ko
기능: 로그인
  쇼핑몰 회원만 상품을 볼 수 있다.

  시나리오: 정상 계정으로 로그인한다
    조건 로그인 화면을 열었다
    만약 아이디 "standard_user", 비밀번호 "secret_sauce"로 로그인하면
    그러면 상품 목록이 보인다

  시나리오 개요: 로그인할 수 없으면 이유를 알려 준다
    조건 로그인 화면을 열었다
    만약 아이디 "<아이디>", 비밀번호 "<비밀번호>"로 로그인하면
    그러면 "<안내 문구>" 안내가 나온다

    예:
      | 아이디          | 비밀번호     | 안내 문구                            |
      | standard_user   | wrong        | Username and password do not match   |
      | locked_out_user | secret_sauce | Sorry, this user has been locked out |
      |                 | secret_sauce | Username is required                 |
