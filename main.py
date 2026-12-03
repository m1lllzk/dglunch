# main.py
# '두근두근 급식실' 스트림릿 앱 (사진 기능 추가 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import os  # 파일이 실제로 있는지 확인할 때 사용합니다.
import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 앱 제목
st.title("두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# 3. 메뉴와 사진 파일 경로를 짝지어 둔 딕셔너리
# 사진 파일은 main.py와 같은 위치의 images 폴더 안에 넣어 주세요.
# (파일 이름은 아래와 똑같이 맞춰야 합니다.)
menu_images = {
    "친환경잡곡밥": "images/japgokbap.jpg",
    "꿀호떡": "images/hotteok.jpg",
    "설렁탕": "images/seolleongtang.jpg",
    "고등어무조림": "images/mackerel.jpg",
    "시금치나물": "images/spinach.jpg",
    "미트볼데리야끼볶음": "images/meatball.jpg",
    "배추김치": "images/kimchi.jpg",
}

# 메뉴 이름 목록만 따로 꺼냅니다.
menus = list(menu_images.keys())

# 4. 하트 수를 저장할 공간 만들기
# st.session_state는 버튼을 눌러 화면이 다시 실행되어도 값을 기억해 줍니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menus}


# 5. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 증가시킵니다.
    st.session_state.hearts[menu_name] += 1


# 6. 메뉴를 한 줄씩 보여 주기
for menu in menus:
    # 화면을 세 칸으로 나눕니다. (사진 / 메뉴 이름 / 하트 버튼)
    col1, col2, col3 = st.columns([2, 3, 2])

    with col1:
        image_path = menu_images[menu]
        # 사진 파일이 있으면 보여 주고, 없으면 안내 문구를 보여 줍니다.
        if os.path.exists(image_path):
            st.image(image_path, width=120)
        else:
            st.caption("📷 사진 준비 중")

    with col2:
        # 메뉴 이름을 글자로 보여 줍니다.
        st.write(f"### {menu}")

    with col3:
        # 버튼 글자에 하트 수를 함께 표시합니다.
        # key는 버튼마다 다른 이름표(중복되면 오류가 납니다).
        st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{menu}",
            on_click=add_heart,
            args=(menu,),
        )
