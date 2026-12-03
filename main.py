# main.py
# '두근두근 급식실' 스트림릿 앱 (식판 버전)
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

# 4. 식판 속 음식 크기 설정 (숫자를 바꿔서 실험해 보세요!)
MIN_SIZE = 50    # 하트가 0개일 때 음식 사진 크기(픽셀)
MAX_SIZE = 150   # 사진이 아무리 커져도 넘지 않는 최대 크기(픽셀)
STEP = 10        # 하트 1개당 커지는 크기(픽셀)

# 5. 하트 수를 저장할 공간 만들기
# st.session_state는 버튼을 눌러 화면이 다시 실행되어도 값을 기억해 줍니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menus}


# 6. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 증가시킵니다.
    st.session_state.hearts[menu_name] += 1


# 7. 메뉴를 한 줄씩 보여 주기 (그림 / 메뉴 이름 / 하트 버튼)
for menu in menus:
    col1, col2, col3 = st.columns([2, 3, 2])

    with col1:
        st.image(menu_images[menu], width=120)

    with col2:
        st.write(f"### {menu}")

    with col3:
        # 버튼 글자에 하트 수를 함께 표시합니다.
        st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{menu}",
            on_click=add_heart,
            args=(menu,),
        )

# 8. 식판 그리기 (화면 맨 아래)
st.divider()
st.subheader("🍱 나의 식판")
st.caption("하트를 많이 받은 음식일수록 식판 위에서 커져요!")

# 식판의 각 칸을 HTML 글자로 하나씩 만들어 모읍니다.
cells = ""
for menu in menus:
    hearts = st.session_state.hearts[menu]
    # 음식 사진 크기 = 최소 크기 + (하트 수 x 한 번에 커지는 크기)
    # min()은 둘 중 작은 값을 골라서, 최대 크기를 넘지 않게 막아 줍니다.
    size = min(MAX_SIZE, MIN_SIZE + hearts * STEP)

    # 칸 하나: 음식 사진 + 메뉴 이름 + 하트 수
    cells += (
        '<div class="cell">'
        f'<img src="{menu_images[menu]}" style="width:{size}px; height:{size}px;">'
        f'<div class="name">{menu}</div>'
        f'<div class="count">❤️ {hearts}</div>'
        "</div>"
    )

# 식판 모양을 꾸미는 CSS와 전체 HTML
# (HTML 줄 앞에 공백을 넣으면 코드 상자로 바뀌어 버리니 왼쪽에 붙여 씁니다.)
tray_html = f"""
<style>
.wrap {{ display: flex; align-items: center; gap: 20px; flex-wrap: wrap; }}
.tray {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 10px;
  background: #b0bec5;
  border: 8px solid #78909c;
  border-radius: 24px;
  padding: 14px;
  flex: 1;
  min-width: 300px;
}}
.cell {{
  background: #eceff1;
  border-radius: 16px;
  height: 200px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  box-shadow: inset 0 2px 6px rgba(0,0,0,0.25);
}}
.cell img {{ object-fit: cover; border-radius: 50%; transition: all 0.4s; }}
.name {{ font-size: 13px; font-weight: bold; margin-top: 6px; color: #263238; }}
.count {{ font-size: 12px; color: #c62828; }}
.tools {{ display: flex; flex-direction: column; align-items: center; gap: 10px; font-size: 56px; }}
</style>
<div class="wrap">
<div class="tray">{cells}</div>
<div class="tools"><div>🥄</div><div>🥢</div></div>
</div>
"""

# unsafe_allow_html=True를 써야 HTML 모양 그대로 화면에 나타납니다.
st.markdown(tray_html, unsafe_allow_html=True)
