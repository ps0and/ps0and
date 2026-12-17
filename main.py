from pathlib import Path
from urllib.parse import urlsplit

import altair as alt
import pandas as pd
import streamlit as st

from studio_styles import STUDIO_CSS


APP_DIR = Path(__file__).resolve().parent
APP_TITLE = "I × AI Studio"
STUDIO_SYMBOL = APP_DIR / "assets" / "ai-rainbow-rounded-symbol.png"
POINTS = pd.DataFrame({"입력 x": [1, 2, 3, 4, 5], "관측값 y": [2, 4, 4, 6, 8]})
SLOPES = [1.0, 1.25, 1.5, 1.75, 2.0]
ACTIVITY_TABS = ["1. 예상하기", "2. 조작하기", "3. 비교하기", "4. 설명하기"]
INTERCEPT = 1
ACCENT = "#c53948"
INK = "#2f2d2b"
BASELINE = "#6c5340"


def predict_y(x, slope):
    return slope * x + INTERCEPT


def squared_error(slope):
    residuals = POINTS["관측값 y"] - predict_y(POINTS["입력 x"], slope)
    return (residuals ** 2).sum()


def make_chart(slope=None, prediction=None):
    x_axis = alt.X("입력 x:Q", scale=alt.Scale(domain=[0, 5.4]), axis=alt.Axis(tickMinStep=1))
    y_axis = alt.Y("관측값 y:Q", scale=alt.Scale(domain=[0, 12]), axis=alt.Axis(tickCount=7))
    observed = alt.Chart(POINTS).mark_circle(color=INK, size=100, opacity=1).encode(
        x=x_axis, y=y_axis, tooltip=["입력 x:Q", "관측값 y:Q"]
    )
    chart = observed
    if slope is not None:
        points = POINTS.assign(예측값=predict_y(POINTS["입력 x"], slope))
        models = [("현재", slope, ACCENT, [1, 0])]
        if prediction is not None:
            models.insert(0, ("첫 예상", prediction, BASELINE, [6, 4]))
        labels, _, colors, dash_patterns = zip(*models)
        lines = pd.DataFrame([
            {"입력 x": x, "직선의 y값": predict_y(x, model_slope), "직선": label}
            for label, model_slope, _, _ in models
            for x in (0, 5.2)
        ])
        residuals = alt.Chart(points).mark_rule(color=ACCENT, opacity=0.55, strokeWidth=2).encode(
            x=x_axis, y=y_axis, y2="예측값:Q", tooltip=["입력 x:Q", "관측값 y:Q", "예측값:Q"]
        )
        model_lines = alt.Chart(lines).mark_line(strokeWidth=2.5).encode(
            x=x_axis,
            y=alt.Y("직선의 y값:Q", title="관측값 y", scale=alt.Scale(domain=[0, 12])),
            color=alt.Color(
                "직선:N", scale=alt.Scale(domain=list(labels), range=list(colors)),
                legend=alt.Legend(title=None, orient="top"),
            ),
            strokeDash=alt.StrokeDash(
                "직선:N", scale=alt.Scale(domain=list(labels), range=list(dash_patterns)),
                legend=None,
            ),
            order=alt.Order("입력 x:Q"),
        )
        chart = model_lines + residuals + observed

    return (
        chart.properties(height=345)
        .configure_view(strokeWidth=0)
        .configure_axis(gridColor="#e6e3e0", domainColor="#89847f", labelFontSize=13, titleFontSize=14)
        .configure_legend(labelFontSize=13)
    )


def record_prediction():
    st.session_state.prediction = st.session_state.prediction_choice
    st.session_state.slope = st.session_state.prediction_choice


def update_slope():
    st.session_state.slope = st.session_state.slope_control


def reset_activity():
    for key in ("prediction", "prediction_choice", "slope", "slope_control"):
        st.session_state.pop(key, None)


def toggle_lesson_overview():
    st.session_state.lesson_overview_open = not st.session_state.get("lesson_overview_open", True)


def toggle_lesson_panel(panel):
    current = st.session_state.get("lesson_panel")
    was_open = st.session_state.get("lesson_overview_open", True)
    st.session_state.lesson_panel = None if was_open and current == panel else panel
    st.session_state.lesson_overview_open = True


def show_login_form():
    profile = st.session_state.get("lesson_profile", {})
    with st.form("lesson_login"):
        st.subheader("로그인")
        with st.container(key="login_fields", horizontal=True, wrap=False, gap="xsmall"):
            group = st.text_input("모둠명", value=profile.get("group", ""))
            student_id = st.text_input("학번", value=profile.get("student_id", ""))
            name = st.text_input("이름", value=profile.get("name", ""))
        if st.form_submit_button("저장", type="primary"):
            group, student_id, name = group.strip(), student_id.strip(), name.strip()
            if group and student_id and name:
                st.session_state.lesson_profile = {"group": group, "student_id": student_id, "name": name}
                st.success("참여 정보를 저장했습니다.")
            else:
                st.error("모둠명, 학번, 이름을 모두 입력해 주세요.")


def show_padlet_form():
    saved_url = st.session_state.get("lesson_padlet_url", "")
    with st.form("lesson_padlet"):
        st.subheader("Padlet")
        url = st.text_input("Padlet 링크", value=saved_url, placeholder="https://padlet.com/…")
        if st.form_submit_button("링크 저장", type="primary"):
            url = url.strip()
            try:
                parts = urlsplit(url)
                valid = parts.scheme == "https" and parts.hostname and not parts.username and not parts.password
            except ValueError:
                valid = False

            if valid and not any(character.isspace() for character in url):
                st.session_state.lesson_padlet_url = url
                saved_url = url
            else:
                st.error("https://로 시작하는 링크를 입력해 주세요.")

    if saved_url:
        st.link_button("Padlet 열기", saved_url)


st.set_page_config(
    page_title=APP_TITLE,
    page_icon=str(STUDIO_SYMBOL),
    layout="wide",
    initial_sidebar_state="collapsed",
)
st.html(STUDIO_CSS)
with st.sidebar:
    with st.container(key="lesson_menu_title", horizontal=True, vertical_alignment="center", gap="small"):
        st.image(str(STUDIO_SYMBOL), width=28)
        st.subheader("수업 차시 선택", width="content")
    lesson = st.selectbox(
        "차시 선택",
        range(1, 10),
        format_func=lambda number: f"{number}차시",
        key="lesson",
        label_visibility="collapsed",
    )

with st.container(key="studio_title", horizontal=True, vertical_alignment="center"):
    st.image(str(STUDIO_SYMBOL), width=48)
    st.title(f":rainbow[{APP_TITLE}]", width="content")
if lesson == 1:
    overview_body = f"""
        <h2 id="lesson-topic">어떤 기울기가 오차를 줄일까?</h2>
        <p>기울기를 먼저 예상한 뒤 직선을 직접 바꿔 봅시다. 오차가 달라진 이유를 그래프를 근거로 설명해 봅시다.</p>
        <dl class="lesson-overview__details">
            <div><dt>관측점</dt><dd>{len(POINTS)}개</dd></div>
            <div><dt>직선의 절편</dt><dd>{INTERCEPT}로 고정</dd></div>
            <div><dt>비교 기준</dt><dd>오차의 제곱합</dd></div>
        </dl>
    """
else:
    overview_body = """
        <h2 id="lesson-topic">실습 준비 중</h2>
        <p>이 차시의 활동을 준비하고 있어요.</p>
    """
active_panel = st.session_state.get("lesson_panel") if lesson == 1 else None
overview_open = st.session_state.get("lesson_overview_open", True)
with st.container(key="lesson_overview"):
    with st.container(
        key="lesson_actions",
        horizontal=True,
        horizontal_alignment="distribute",
        vertical_alignment="center",
        gap="xsmall",
    ):
        with st.container(horizontal=True, width="content", vertical_alignment="center", gap="xsmall"):
            arrow_key = "lesson_fold_down" if overview_open else "lesson_fold_right"
            with st.container(key=arrow_key, width="content"):
                st.button(
                    ">",
                    key="lesson_fold",
                    help="오늘의 수업 접기" if overview_open else "오늘의 수업 펼치기",
                    on_click=toggle_lesson_overview,
                )
            st.markdown("**오늘의 수업**", width="content")
        if lesson == 1:
            with st.container(key="lesson_action_buttons", horizontal=True, width="content", gap="xsmall"):
                st.button(
                    "1차시", type="primary" if active_panel is None else "secondary",
                    on_click=toggle_lesson_panel, args=(None,),
                )
                st.button(
                    "로그인", type="primary" if active_panel == "login" else "secondary",
                    on_click=toggle_lesson_panel, args=("login",),
                )
                st.button(
                    "Padlet", type="primary" if active_panel == "padlet" else "secondary",
                    on_click=toggle_lesson_panel, args=("padlet",),
                )
        else:
            st.html(f'<span class="lesson-overview__number">{lesson}차시</span>', width="content")

    with st.container(key="lesson_reveal"):
        with st.container():
            if active_panel is not None:
                with st.container(key="lesson_input", border=True):
                    if active_panel == "login":
                        show_login_form()
                    else:
                        show_padlet_form()
            else:
                st.html(f'<section class="lesson-overview__body" aria-labelledby="lesson-topic">{overview_body}</section>')

if lesson != 1:
    st.stop()

prediction = st.session_state.get("prediction")
slope = st.session_state.get("slope")
predict_tab, explore_tab, compare_tab, explain_tab = st.tabs(
    ACTIVITY_TABS,
    key="activity_stages",
    on_change="rerun",
)
start_hint = "1. 예상하기 탭에서 기울기를 먼저 골라 주세요."

with predict_tab:
    graph, controls = st.columns([2.35, 1], gap="large")
    with graph, st.container(border=True):
        st.subheader("관측값")
        if predict_tab.open:
            st.altair_chart(make_chart(), width="stretch", theme=None)
    with controls, st.container(border=True):
        if prediction is None:
            st.markdown("오차의 제곱합이 가장 작을 것 같은 기울기를 골라 보세요.")
            st.select_slider("예상 기울기", options=SLOPES, value=1.5, key="prediction_choice")
            st.button("첫 예상 저장", type="primary", width="stretch", on_click=record_prediction)
        else:
            st.success(f"첫 예상 기울기 {prediction:g}을 저장했습니다.")
            st.markdown("**2. 조작하기** 탭에서 직선을 확인해 보세요.")
            st.button("처음부터 다시 하기", on_click=reset_activity)

with explore_tab:
    if prediction is None:
        st.info(start_hint)
    else:
        graph, controls = st.columns([2.35, 1], gap="large")
        with graph, st.container(border=True):
            st.subheader("관측값과 현재 직선")
            if explore_tab.open:
                st.altair_chart(make_chart(slope), width="stretch", theme=None)
            st.caption("세로선은 같은 x에서 예측값과 관측값 사이의 거리입니다.")
        with controls, st.container(border=True):
            st.markdown("기울기를 바꿀 때 점과 직선 사이의 거리가 어떻게 달라지는지 살펴보세요.")
            st.select_slider(
                "현재 기울기", options=SLOPES, value=slope,
                key="slope_control", on_change=update_slope,
            )
            st.markdown(f"현재 직선 **ŷ = {slope:g}x + {INTERCEPT}**")

if compare_tab.open:
    with compare_tab:
        if prediction is None:
            st.info(start_hint)
        else:
            graph, results = st.columns([2.35, 1], gap="large")
            with graph, st.container(border=True):
                st.subheader("첫 예상과 현재 직선")
                st.altair_chart(make_chart(slope, prediction), width="stretch", theme=None)
                if slope == prediction:
                    st.caption("두 기울기가 같아 직선이 겹쳐 보입니다. 2. 조작하기에서 기울기를 바꿔 보세요.")
            with results, st.container(border=True):
                first_error = squared_error(prediction)
                error = squared_error(slope)
                st.metric(f"첫 예상의 오차 제곱합 · 기울기 {prediction:g}", f"{first_error:.2f}")
                st.metric(
                    f"현재 오차의 제곱합 · 기울기 {slope:g}", f"{error:.2f}",
                    delta=f"{error - first_error:+.2f}", delta_color="inverse",
                )
                st.caption("변화량은 현재 오차의 제곱합에서 첫 예상의 오차의 제곱합을 뺀 값입니다.")

with explain_tab:
    if prediction is None:
        st.info(start_hint)
    elif slope == prediction:
        st.info("2. 조작하기 탭에서 첫 예상과 다른 기울기를 골라 두 직선을 비교해 보세요.")
    else:
        with st.container(border=True):
            st.subheader("그래프를 근거로 설명하기")
            st.markdown(f"기울기를 **{prediction:g}**에서 **{slope:g}**로 바꿨을 때를 설명해 보세요.")
            st.markdown(
                "1. 예측값이 관측값에 더 가까워진 점과 더 멀어진 점을 찾아보세요. "
                "그런 점이 없다면 그 이유를 설명해 보세요.\n"
                "2. 각 점에서 거리의 제곱이 어떻게 달라졌나요? "
                "그 변화들을 바탕으로 오차의 제곱합이 달라진 이유를 설명해 보세요."
            )
