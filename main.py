# main.py
# '두근두근 급식실' 스트림릿 앱 (인터넷 주소로 그림 불러오기 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 앱 제목
st.title("두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# 3. 메뉴 이름과 그림 주소(URL)를 짝지어 둔 딕셔너리
# 딕셔너리는 '이름: 값' 형태로 짝을 지어 저장하는 자료형입니다.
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

# 4. 하트 수를 저장할 공간 만들기
# st.session_state는 버튼을 눌러 화면이 다시 실행되어도 값을 기억해 줍니다.
# 처음 실행할 때만 메뉴마다 하트 수를 0으로 만들어 둡니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menus}


# 5. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 증가시킵니다.
    st.session_state.hearts[menu_name] += 1


# 6. 메뉴를 한 줄씩 보여 주기
for menu in menus:
    # 화면을 세 칸으로 나눕니다. (그림 / 메뉴 이름 / 하트 버튼)
    # 그림이 메뉴 이름의 왼쪽에 오도록 첫 번째 칸에 둡니다.
    col1, col2, col3 = st.columns([2, 3, 2])

    with col1:
        # 인터넷 주소의 그림을 불러와 보여 줍니다.
        # width=120은 그림의 가로 크기(픽셀)입니다.
        st.image(menu_images[menu], width=120)

    with col2:
        # 메뉴 이름을 글자로 보여 줍니다.
        st.write(f"### {menu}")

    with col3:
        # 버튼 글자에 하트 수를 함께 표시합니다.
        # key는 버튼마다 다른 이름표(중복되면 오류가 납니다).
        # on_click은 버튼을 눌렀을 때 실행할 함수, args는 그 함수에 넘겨줄 값입니다.
        st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{menu}",
            on_click=add_heart,
            args=(menu,),
        )
