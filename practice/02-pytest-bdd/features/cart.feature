# language: ko
기능: 장바구니
  사고 싶은 상품을 모아 두고, 마음이 바뀌면 뺄 수 있다.

  배경:
    조건 로그인해서 상품 목록을 보고 있다

  시나리오: 상품을 담으면 개수가 표시된다
    만약 "Sauce Labs Backpack"을 장바구니에 담으면
    그러면 장바구니 개수가 1개로 표시된다

  시나리오: 여러 상품을 담는다
    만약 "Sauce Labs Backpack"을 장바구니에 담으면
    그리고 "Sauce Labs Fleece Jacket"을 장바구니에 담으면
    그러면 장바구니 개수가 2개로 표시된다

  시나리오: 상품 목록에서 담은 상품을 뺀다
    조건 "Sauce Labs Backpack"을 장바구니에 담았다
    만약 "Sauce Labs Backpack"을 장바구니에서 빼면
    그러면 장바구니가 비어 있다
