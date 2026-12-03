# main.py
# '두근두근 급식실' 스트림릿 앱 (식판 칸 크기 조정 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 앱 제목
st.title("두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# 3. 메뉴 이름과 그림 주소(URL)를 짝지어 둔 딕셔너리
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 메뉴 이름 목록만 따로 꺼냅니다.
menus = list(menu_images.keys())

# 4. 식판 아래쪽 칸에 들어갈 메뉴(밥, 국)와 위쪽 칸에 들어갈 나머지 메뉴
bottom_menus = ["친환경잡곡밥", "설렁탕"]
top_menus = [m for m in menus if m not in bottom_menus]  # 남은 5개

# 5. 식판 모양 설정 (숫자를 바꿔서 실험해 보세요!)
MIN_SIZE = 40            # 하트가 0개일 때 음식 사진 크기(픽셀)
MAX_SIZE = 130           # 최대 크기(픽셀)
STEP = 10                # 하트 1개당 커지는 크기(픽셀)
ROW_RATIO = "2fr 3fr"    # 위:아래 높이 비율 (처음 요청한 비율은 "2fr 5fr")
BOTTOM_WIDTH = "70%"     # 아래쪽 밥·국 칸이 차지하는 가로 폭

# 6. 하트 수를 저장할 공간 만들기
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menus}


# 7. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    st.session_state.hearts[menu_name] += 1


# 8. 메뉴를 한 줄
