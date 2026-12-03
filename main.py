# main.py
# '두근두근 급식실' 스트림릿 앱 (모바일 대응 + 높아지는 시상대 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import random  # 눈송이의 위치와 속도를 무작위로 정할 때 사용합니다.
import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 배경(남색), 글자색, 버튼 모양, 모바일에서도 가로 배치를 유지하는 CSS
st.markdown(
    """
<style>
.stApp { background: #0d1b4c; }
.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp span,
.stApp label, .stApp div[data-testid="stCaptionContainer"] { color: #f1f5ff; }

/* 좋아요/싫어요 버튼: 배경은 밝게, 글자(숫자)는 검은색 */
.stApp .stButton button {
  background-color: #f1f5ff;
  border: 1px solid #c5cae9;
}
.stApp .stButton button,
.stApp .stButton button p,
.stApp .stButton button span,
.stApp .stButton button div { color: #000000 !important; }

/* 핸드폰(좁은 화면)에서도 칸들이 세로로 쌓이지 않고 PC처럼 가로로 놓이게 합니다. */
div[data-testid="stHorizontalBlock"] {
  flex-direction: row !important;
  flex-wrap: nowrap !important;
  align-items: center;
}
div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"],
div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
  min-width: 0 !important;
}
/* 좁은 화면에서는 메뉴 이름 글자와 버튼을 조금 작게 */
@media (max-width: 640px) {
  .stApp h3 { font-size: 1rem !important; }
  .stApp .stButton button { padding: 0.25rem 0.4rem; font-size: 0.85rem; }
}
</style>
""",
    unsafe_allow_html=True,
)

# 3. 눈 내리는 효과 만들기
SNOW_COUNT = 40  # 눈송이 개수 (숫자를 바꿔서 실험해 보세요!)
snow_html = ""
for i in range(SNOW_COUNT):
    left = random.randint(0, 100)             # 가로 위치(%)
    size = random.randint(10, 24)             # 눈송이 크기(px)
    duration = random.randint(8, 18)          # 떨어지는 데 걸리는 시간(초)
    delay = random.randint(0, 10)             # 시작을 늦추는 시간(초)
    snow_html += (
        f'<div class="snow" style="left:{left}%; font-size:{size}px; '
        f'animation-duration:{duration}s; animation-delay:-{delay}s;">❄</div>'
    )

st.markdown(
    f"""
<style>
.snow {{
  position: fixed;
  top: -30px;
  color: white;
  opacity: 0.8;
  pointer-events: none;
  z-index: 9999;
  animation-name: fall;
  animation-timing-function: linear;
  animation-iteration-count: infinite;
}}
@keyframes fall {{
  to {{ transform: translateY(110vh); }}
}}
</style>
{snow_html}
""",
    unsafe_allow_html=True,
)

# 4. 앱 제목
st.title("두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# 5. 메뉴 이름과 그림 주소(URL)를 짝지어 둔 딕셔너리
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

# 6. 식판 아래쪽 칸(밥, 국)과 위쪽 칸(나머지 메뉴)
bottom_menus = ["친환경잡곡밥", "설렁탕"]
top_menus = [m for m in menus if m not in bottom_menus]  # 남은 5개

# 7. 모양 설정 (숫자를 바꿔서 실험해 보세요!)
MIN_SIZE = 30          # 사진이 가장 작아질 때의 크기(픽셀)
BASE_SIZE = 70         # 점수 0일 때의 기본 크기(픽셀)
MAX_SIZE = 110         # 가장 커질 때의 크기(픽셀)
BOTTOM_MIN_SIZE = 60   # 밥·국이 가장 작아질 때의 크기(픽셀)
BOTTOM_BASE_SIZE = 110 # 밥·국의 기본 크기(픽셀)
BOTTOM_MAX_SIZE = 150  # 밥·국이 가장 커질 때의 크기(픽셀)
STEP = 8               # 점수 1점당 변하는 크기(픽셀)
ROW_RATIO = "2fr 4fr"  # 위:아래 높이 비율
EDGE = 14              # 식판 바깥 두께 = 칸 사이 벽 두께(픽셀)
TRAY_WIDTH = 900       # 식판 기준 가로(픽셀) - 화면이 좁으면 이 비율 그대로 줄어듭니다
TRAY_HEIGHT = 440      # 식판 기준 세로(픽셀)
STAND_BASE = 60        # 시상대 단상의 기본 높이(픽셀)
STAND_STEP = 12        # 점수 1점당 단상이 높아지는 높이(픽셀)
STAND_MAX = 220        # 단상 최대 높이(픽셀)

# 8. 좋아요/싫어요 수를 저장할 공간 만들기
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menus}
if "dislikes" not in st.session_state:
    st.session_state.dislikes = {menu: 0 for menu in menus}


# 9. 버튼을 눌렀을 때 실행될 함수들
def add_heart(menu_name):
    st.session_state.hearts[menu_name] += 1


def add_dislike(menu_name):
    st.session_state.dislikes[menu_name] += 1


# 점수 = 좋아요 - 싫어요
def get_score(menu_name):
    return st.session_state.hearts[menu_name] - st.session_state.dislikes[menu_name]


# 10. 시상식 순위 만들기 (맨 위에 보여 줍니다)
st.header("🏆 오늘의 급식 시상식")

# 점수가 높은 순으로 줄을 세웁니다.
ranked = sorted(menus, key=get_score, reverse=True)
# 점수가 0보다 큰 메뉴 중 상위 3개만 시상대에 올립니다.
podium_menus = [m for m in ranked if get_score(m) > 0][:3]

if len(podium_menus) == 0:
    st.caption("아직 순위가 없어요. 좋아요를 눌러 1등을 뽑아 보세요! 👇")
else:
    medals = ["🥇", "🥈", "🥉"]
    colors = ["#ffd54f", "#cfd8dc", "#d7a173"]

    # 화면 배치 순서는 2등 - 1등 - 3등입니다. (0=1등)
    order = [1, 0, 2]
    podium_html = ""
    for rank in order:
        if rank < len(podium_menus):
            name = podium_menus[rank]
            score = get_score(name)
            # 단상 높이 = 기본 높이 + 점수 x 높이 단계 (최대 높이를 넘지 않게)
            stand_h = min(STAND_MAX, STAND_BASE + score * STAND_STEP)
            podium_html += (
                '<div class="pod">'
                f'<div class="medal">{medals[rank]}</div>'
                f'<img src="{menu_images[name]}">'
                f'<div class="pname">{name}</div>'
                f'<div class="score">{score}점</div>'
                f'<div class="stand" style="height:{stand_h}px; background:{colors[rank]};">'
                f'{rank + 1}</div>'
                "</div>"
            )
        else:
            podium_html += '<div class="pod"></div>'

    st.markdown(
        f"""
<style>
.podium {{ display: flex; flex-wrap: nowrap; justify-content: center; align-items: flex-end; gap: 8px; margin: 10px 0 20px 0; }}
.pod {{ flex: 1; min-width: 0; max-width: 170px; display: flex; flex-direction: column; align-items: center; text-align: center; }}
.pod .medal {{ font-size: clamp(22px, 6vw, 34px); line-height: 1; }}
.pod img {{ width: clamp(48px, 14vw, 80px); height: clamp(48px, 14vw, 80px); object-fit: cover; border-radius: 50%; margin: 4px 0; }}
.pod .pname {{ font-size: clamp(10px, 2.8vw, 13px); font-weight: bold; color: #f1f5ff; }}
.pod .score {{ font-size: clamp(10px, 2.6vw, 12px); color: #ffe082; margin-bottom: 4px; }}
.pod .stand {{
  width: 100%;
  border-radius: 10px 10px 0 0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32px;
  font-weight: bold;
  color: #263238;
  transition: height 0.4s;
}}
</style>
<div class="podium">{podium_html}</div>
""",
        unsafe_allow_html=True,
    )

st.divider()

# 11. 메뉴를 한 줄씩 보여 주기 (그림 / 메뉴 이름 / 좋아요 버튼 / 싫어요 버튼)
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


# 12. 식판 칸 하나를 HTML로 만드는 함수
def make_cell(menu, is_bottom=False):
    score = get_score(menu)
    if is_bottom:
        size = max(BOTTOM_MIN_SIZE, min(BOTTOM_MAX_SIZE, BOTTOM_BASE_SIZE + score * STEP))
    else:
        size = max(MIN_SIZE, min(MAX_SIZE, BASE_SIZE + score * STEP))
    return (
        '<div class="cell">'
        f'<img src="{menu_images[menu]}" style="width:{size}px; height:{size}px;">'
        f'<div class="name">{menu}</div>'
        "</div>"
    )


top_cells = "".join(make_cell(m) for m in top_menus)
bottom_cells = "".join(make_cell(m, is_bottom=True) for m in bottom_menus)

# 13. 식판 그리기 (화면 맨 아래)
st.divider()
st.subheader("🍱 나의 식판")
st.caption("좋아요가 많을수록 커지고, 싫어요가 많을수록 작아져요!")

# 식판 전체(숟가락 + 식판 + 젓가락)를 한 줄로 두고, 화면이 좁으면 통째로 축소합니다.
# 축소는 CSS의 zoom이 아니라 SVG 대신 'width:100%' + aspect-ratio 비율로 처리합니다.
tray_html = f"""
<style>
.scene {{
  display: flex;
  flex-wrap: nowrap;
  align-items: center;
  justify-content: center;
  gap: 1.5%;
  width: 100%;
}}
.tool {{ font-size: clamp(28px, 8vw, 80px); line-height: 1; flex: 0 0 auto; }}
.tray {{
  display: grid;
  grid-template-rows: {ROW_RATIO};
  gap: {EDGE}px;
  background: #78909c;
  border-radius: 24px;
  padding: {EDGE}px;
  flex: 1 1 auto;
  min-width: 0;
  max-width: {TRAY_WIDTH}px;
  aspect-ratio: {TRAY_WIDTH} / {TRAY_HEIGHT};
  box-sizing: border-box;
}}
.top {{
  display: grid;
  grid-template-columns: repeat({len(top_menus)}, 1fr);
  gap: {EDGE}px;
  min-height: 0;
  min-width: 0;
}}
.bottom {{
  display: grid;
  grid-template-columns: repeat({len(bottom_menus)}, 1fr);
  gap: {EDGE}px;
  min-height: 0;
  min-width: 0;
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
  min-width: 0;
  box-shadow: inset 0 2px 6px rgba(0,0,0,0.3);
}}
.cell img {{ object-fit: cover; border-radius: 50%; border: none; transition: all 0.4s; max-width: 90%; max-height: 80%; }}
.name {{ font-size: clamp(8px, 1.6vw, 12px); font-weight: bold; margin-top: 4px; color: #263238 !important; }}
</style>
<div class="scene">
<div class="tool">🥄</div>
<div class="tray">
<div class="top">{top_cells}</div>
<div class="bottom">{bottom_cells}</div>
</div>
<div class="tool">🥢</div>
</div>
"""

st.markdown(tray_html, unsafe_allow_html=True)
