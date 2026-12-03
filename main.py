# main.py
# '두근두근 급식실' 스트림릿 앱 (좋아요/싫어요 + 1등 빛나기 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="오늘의 급식은?", page_icon="❤️")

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
MIN_SIZE = 30          # 사진이 가장 작아질 때의 크기(픽셀)
BASE_SIZE = 70         # 좋아요와 싫어요가 같을 때(점수 0)의 기본 크기(픽셀)
MAX_SIZE = 110         # 가장 커질 때의 크기(픽셀)
STEP = 8               # 점수 1점당 변하는 크기(픽셀)
ROW_RATIO = "2fr 4fr"  # 위:아래 높이 비율
TRAY_HEIGHT = 440      # 식판 전체 높이(픽셀)
EDGE = 14              # 식판 바깥 두께 = 칸 사이 벽 두께(픽셀)

# 6. 좋아요/싫어요 수를 저장할 공간 만들기
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menus}
if "dislikes" not in st.session_state:
    st.session_state.dislikes = {menu: 0 for menu in menus}


# 7. 버튼을 눌렀을 때 실행될 함수들
def add_heart(menu_name):
    st.session_state.hearts[menu_name] += 1


def add_dislike(menu_name):
    st.session_state.dislikes[menu_name] += 1


# 점수 = 좋아요 - 싫어요
def get_score(menu_name):
    return st.session_state.hearts[menu_name] - st.session_state.dislikes[menu_name]


# 8. 메뉴를 한 줄씩 보여 주기 (그림 / 메뉴 이름 / 좋아요 버튼 / 싫어요 버튼)
for menu in menus:
    col1, col2, col3, col4 = st.columns([2, 3, 1.5, 1.5])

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

    with col4:
        st.button(
            f"👎 {st.session_state.dislikes[menu]}",
            key=f"dislike_{menu}",
            on_click=add_dislike,
            args=(menu,),
        )

# 9. 1등 찾기
# 점수가 가장 높은 메뉴가 1등입니다. 점수가 모두 0이면 1등이 없습니다.
# (점수가 같은 메뉴가 여러 개면 모두 1등으로 빛납니다.)
best_score = max(get_score(m) for m in menus)
winners = [m for m in menus if get_score(m) == best_score] if best_score > 0 else []


# 10. 식판 칸 하나를 HTML로 만드는 함수
def make_cell(menu):
    score = get_score(menu)
    # 사진 크기 = 기본 크기 + (점수 x 변화량)
    # max()로 최소 크기 아래로, min()으로 최대 크기 위로 가지 않게 막습니다.
    size = max(MIN_SIZE, min(MAX_SIZE, BASE_SIZE + score * STEP))
    # 1등이면 'glow' 클래스를 붙여서 빛나게 합니다.
    glow = " glow" if menu in winners else ""
    return (
        '<div class="cell">'
        f'<img class="{glow}" src="{menu_images[menu]}" style="width:{size}px; height:{size}px;">'
        f'<div class="name">{menu}</div>'
        "</div>"
    )


top_cells = "".join(make_cell(m) for m in top_menus)
bottom_cells = "".join(make_cell(m) for m in bottom_menus)

# 11. 식판 그리기 (화면 맨 아래)
st.divider()
st.subheader("🍱 나의 식판")
st.caption("좋아요가 많을수록 커지고, 싫어요가 많을수록 작아져요! 1등 음식은 빛나요 ✨")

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
/* 1등 음식: 황금빛이 깜빡이며 빛납니다 */
.cell img.glow {{
  animation: shine 1.5s ease-in-out infinite alternate;
}}
@keyframes shine {{
  from {{ box-shadow: 0 0 8px 3px #ffe082; }}
  to {{ box-shadow: 0 0 22px 10px #ffca28; }}
}}
.name {{ font-size: 12px; font-weight: bold; margin-top: 4px; color: #263238; }}
.tools {{ display: flex; flex-direction: column; align-items: center; gap: 20px; font-size: 70px; line-height: 1; }}
.tools .row {{ display: flex; gap: 10px; }}
</style>
<div class="wrap">
<div class="tray">
<div class="top">{top_cells}</div>
<div class="bottom">{bottom_cells}</div>
</div>
<div class="tools"><div class="row"><span>🥄</span><span>🥢</span></div></div>
</div>
"""

# unsafe_allow_html=True를 써야 HTML 모양 그대로 화면에 나타납니다.
st.markdown(tray_html, unsafe_allow_html=True)
