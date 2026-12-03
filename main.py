# main.py
# '두근두근 급식실' 스트림릿 앱 (식판 세로 압축 버전)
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

# 4. 식판 아래쪽 칸(밥, 국)과 위쪽 칸(나머지 메뉴)
bottom_menus = ["친환경잡곡밥", "설렁탕"]
top_menus = [m for m in menus if m not in bottom_menus]  # 남은 5개

# 5. 식판 모양 설정 (숫자를 바꿔서 실험해 보세요!)
MIN_SIZE = 30          # 하트가 0개일 때 음식 사진 크기(픽셀)
MAX_SIZE = 90          # 최대 크기(픽셀)
STEP = 8               # 하트 1개당 커지는 크기(픽셀)
ROW_RATIO = "2fr 4fr"  # 위:아래 높이 비율
TRAY_HEIGHT = 380      # 식판 전체 높이(픽셀) - 더 압축하려면 줄이세요
EDGE = 14              # 식판 바깥 두께 = 칸 사이 벽 두께(픽셀)
WATER = "🥛"           # 물컵 모양

# 6. 하트 수를 저장할 공간 만들기
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menus}


# 7. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    st.session_state.hearts[menu_name] += 1


# 8. 메뉴를 한 줄씩 보여 주기 (그림 / 메뉴 이름 / 하트 버튼)
for menu in menus:
    col1, col2, col3 = st.columns([2, 3, 2])

    with col1:
        st.image(menu_images[menu], width=120)

    with col2:
        st.write(f"### {menu}")

    with col3:
        st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{menu}",
            on_click=add_heart,
            args=(menu,),
        )


# 9. 식판 칸 하나를 HTML로 만드는 함수
def make_cell(menu):
    hearts = st.session_state.hearts[menu]
    # 사진 크기 = 최소 크기 + (하트 수 x 한 번에 커지는 크기), 최대 크기는 넘지 않게
    size = min(MAX_SIZE, MIN_SIZE + hearts * STEP)
    # 식판 안에는 하트 수를 보여 주지 않습니다.
    return (
        '<div class="cell">'
        f'<img src="{menu_images[menu]}" style="width:{size}px; height:{size}px;">'
        f'<div class="name">{menu}</div>'
        "</div>"
    )


top_cells = "".join(make_cell(m) for m in top_menus)
bottom_cells = "".join(make_cell(m) for m in bottom_menus)

# 10. 식판 그리기 (화면 맨 아래)
st.divider()
st.subheader("🍱 나의 식판")
st.caption("하트를 많이 받은 음식일수록 식판 위에서 커져요!")

# (HTML 줄 앞에 공백을 넣으면 코드 상자로 바뀌므로 왼쪽에 붙여 씁니다.)
tray_html = f"""
<style>
.wrap {{ display: flex; align-items: center; gap: 24px; flex-wrap: wrap; }}
.tray {{
  display: grid;
  grid-template-rows: {ROW_RATIO};
  gap: {EDGE}px;
  background: #78909c;
  border-radius: 24px;
  padding: {EDGE}px;
  flex: 1;
  min-width: 320px;
  height: {TRAY_HEIGHT}px;
  box-sizing: border-box;
}}
.top {{
  display: grid;
  grid-template-columns: repeat({len(top_menus)}, 1fr);
  gap: {EDGE}px;
  min-height: 0;
}}
.bottom {{
  display: grid;
  grid-template-columns: repeat({len(bottom_menus)}, 1fr);
  gap: {EDGE}px;
  min-height: 0;
}}
.cell {{
  background: #eceff1;
  border-radius: 16px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  overflow: hidden;
  min-height: 0;
  box-shadow: inset 0 2px 6px rgba(0,0,0,0.3);
}}
.cell img {{ object-fit: cover; border-radius: 50%; border: none; transition: all 0.4s; max-width: 100%; }}
.name {{ font-size: 12px; font-weight: bold; margin-top: 4px; color: #263238; }}
.tools {{ display: flex; flex-direction: column; align-items: center; gap: 20px; font-size: 70px; line-height: 1; }}
.tools .row {{ display: flex; gap: 10px; }}
</style>
<div class="wrap">
<div class="tray">
<div class="top">{top_cells}</div>
<div class="bottom">{bottom_cells}</div>
</div>
<div class="tools"><div class="row"><span>🥄</span><span>🥢</span><span>{WATER}</span></div></div>
</div>
"""

# unsafe_allow_html=True를 써야 HTML 모양 그대로 화면에 나타납니다.
st.markdown(tray_html, unsafe_allow_html=True)
