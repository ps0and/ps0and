from pathlib import Path
from urllib.parse import urlsplit

import altair as alt
import pandas as pd
import streamlit as st

from studio_styles import STUDIO_CSS


APP_DIR = Path(__file__).resolve().parent
APP_TITLE = "I 횞 AI Studio"
STUDIO_SYMBOL = APP_DIR / "assets" / "ai-rainbow-rounded-symbol.png"
POINTS = pd.DataFrame({"?낅젰 x": [1, 2, 3, 4, 5], "愿痢↔컪 y": [2, 4, 4, 6, 8]})
SLOPES = [1.0, 1.25, 1.5, 1.75, 2.0]
ACTIVITY_TABS = ["1. ?덉긽?섍린", "2. 議곗옉?섍린", "3. 鍮꾧탳?섍린", "4. ?ㅻ챸?섍린"]
INTERCEPT = 1
ACCENT = "#c53948"
INK = "#2f2d2b"
BASELINE = "#6c5340"


def predict_y(x, slope):
    return slope * x + INTERCEPT


def squared_error(slope):
    residuals = POINTS["愿痢↔컪 y"] - predict_y(POINTS["?낅젰 x"], slope)
    return (residuals ** 2).sum()


def make_chart(slope=None, prediction=None):
    x_axis = alt.X("?낅젰 x:Q", scale=alt.Scale(domain=[0, 5.4]), axis=alt.Axis(tickMinStep=1))
    y_axis = alt.Y("愿痢↔컪 y:Q", scale=alt.Scale(domain=[0, 12]), axis=alt.Axis(tickCount=7))
    observed = alt.Chart(POINTS).mark_circle(color=INK, size=100, opacity=1).encode(
        x=x_axis, y=y_axis, tooltip=["?낅젰 x:Q", "愿痢↔컪 y:Q"]
    )
    chart = observed
    if slope is not None:
        points = POINTS.assign(?덉륫媛?predict_y(POINTS["?낅젰 x"], slope))
        models = [("?꾩옱", slope, ACCENT, [1, 0])]
        if prediction is not None:
            models.insert(0, ("泥??덉긽", prediction, BASELINE, [6, 4]))
        labels, _, colors, dash_patterns = zip(*models)
        lines = pd.DataFrame([
            {"?낅젰 x": x, "吏곸꽑??y媛?: predict_y(x, model_slope), "吏곸꽑": label}
            for label, model_slope, _, _ in models
            for x in (0, 5.2)
        ])
        residuals = alt.Chart(points).mark_rule(color=ACCENT, opacity=0.55, strokeWidth=2).encode(
            x=x_axis, y=y_axis, y2="?덉륫媛?Q", tooltip=["?낅젰 x:Q", "愿痢↔컪 y:Q", "?덉륫媛?Q"]
        )
        model_lines = alt.Chart(lines).mark_line(strokeWidth=2.5).encode(
            x=x_axis,
            y=alt.Y("吏곸꽑??y媛?Q", title="愿痢↔컪 y", scale=alt.Scale(domain=[0, 12])),
            color=alt.Color(
                "吏곸꽑:N", scale=alt.Scale(domain=list(labels), range=list(colors)),
                legend=alt.Legend(title=None, orient="top"),
            ),
            strokeDash=alt.StrokeDash(
                "吏곸꽑:N", scale=alt.Scale(domain=list(labels), range=list(dash_patterns)),
                legend=None,
            ),
            order=alt.Order("?낅젰 x:Q"),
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
        st.subheader("濡쒓렇??)
        with st.container(key="login_fields", horizontal=True, wrap=False, gap="xsmall"):
            group = st.text_input("紐⑤몺紐?, value=profile.get("group", ""))
            student_id = st.text_input("?숇쾲", value=profile.get("student_id", ""))
            name = st.text_input("?대쫫", value=profile.get("name", ""))
        if st.form_submit_button("???, type="primary"):
            group, student_id, name = group.strip(), student_id.strip(), name.strip()
            if group and student_id and name:
                st.session_state.lesson_profile = {"group": group, "student_id": student_id, "name": name}
                st.success("李몄뿬 ?뺣낫瑜???ν뻽?듬땲??")
            else:
                st.error("紐⑤몺紐? ?숇쾲, ?대쫫??紐⑤몢 ?낅젰??二쇱꽭??")


def show_padlet_form():
    saved_url = st.session_state.get("lesson_padlet_url", "")
    with st.form("lesson_padlet"):
        st.subheader("Padlet")
        url = st.text_input("Padlet 留곹겕", value=saved_url, placeholder="https://padlet.com/??)
        if st.form_submit_button("留곹겕 ???, type="primary"):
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
                st.error("https://濡??쒖옉?섎뒗 留곹겕瑜??낅젰??二쇱꽭??")

    if saved_url:
        st.link_button("Padlet ?닿린", saved_url)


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
        st.subheader("?섏뾽 李⑥떆 ?좏깮", width="content")
    lesson = st.selectbox(
        "李⑥떆 ?좏깮",
        range(1, 10),
        format_func=lambda number: f"{number}李⑥떆",
        key="lesson",
        label_visibility="collapsed",
    )

with st.container(key="studio_title", horizontal=True, vertical_alignment="center"):
    st.image(str(STUDIO_SYMBOL), width=48)
    st.title(f":rainbow[{APP_TITLE}]", width="content")
if lesson == 1:
    overview_body = f"""
        <h2 id="lesson-topic">?대뼡 湲곗슱湲곌? ?ㅼ감瑜?以꾩씪源?</h2>
        <p>湲곗슱湲곕? 癒쇱? ?덉긽????吏곸꽑??吏곸젒 諛붽퓭 遊낆떆?? ?ㅼ감媛 ?щ씪吏??댁쑀瑜?洹몃옒?꾨? 洹쇨굅濡??ㅻ챸??遊낆떆??</p>
        <dl class="lesson-overview__details">
            <div><dt>愿痢≪젏</dt><dd>{len(POINTS)}媛?/dd></div>
            <div><dt>吏곸꽑???덊렪</dt><dd>{INTERCEPT}濡?怨좎젙</dd></div>
            <div><dt>鍮꾧탳 湲곗?</dt><dd>?ㅼ감???쒓낢??/dd></div>
        </dl>
    """
else:
    overview_body = """
        <h2 id="lesson-topic">?ㅼ뒿 以鍮?以?/h2>
        <p>??李⑥떆???쒕룞??以鍮꾪븯怨??덉뼱??</p>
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
                    help="?ㅻ뒛???섏뾽 ?묎린" if overview_open else "?ㅻ뒛???섏뾽 ?쇱튂湲?,
                    on_click=toggle_lesson_overview,
                )
            st.markdown("**?ㅻ뒛???섏뾽**", width="content")
        if lesson == 1:
            with st.container(key="lesson_action_buttons", horizontal=True, width="content", gap="xsmall"):
                st.button(
                    "1李⑥떆", type="primary" if active_panel is None else "secondary",
                    on_click=toggle_lesson_panel, args=(None,),
                )
                st.button(
                    "濡쒓렇??, type="primary" if active_panel == "login" else "secondary",
                    on_click=toggle_lesson_panel, args=("login",),
                )
                st.button(
                    "Padlet", type="primary" if active_panel == "padlet" else "secondary",
                    on_click=toggle_lesson_panel, args=("padlet",),
                )
        else:
            st.html(f'<span class="lesson-overview__number">{lesson}李⑥떆</span>', width="content")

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
start_hint = "1. ?덉긽?섍린 ??뿉??湲곗슱湲곕? 癒쇱? 怨⑤씪 二쇱꽭??"

with predict_tab:
    graph, controls = st.columns([2.35, 1], gap="large")
    with graph, st.container(border=True):
        st.subheader("愿痢↔컪")
        if predict_tab.open:
            st.altair_chart(make_chart(), width="stretch", theme=None)
    with controls, st.container(border=True):
        if prediction is None:
            st.markdown("?ㅼ감???쒓낢?⑹씠 媛???묒쓣 寃?媛숈? 湲곗슱湲곕? 怨⑤씪 蹂댁꽭??")
            st.select_slider("?덉긽 湲곗슱湲?, options=SLOPES, value=1.5, key="prediction_choice")
            st.button("泥??덉긽 ???, type="primary", width="stretch", on_click=record_prediction)
        else:
            st.success(f"泥??덉긽 湲곗슱湲?{prediction:g}????ν뻽?듬땲??")
            st.markdown("**2. 議곗옉?섍린** ??뿉??吏곸꽑???뺤씤??蹂댁꽭??")
            st.button("泥섏쓬遺???ㅼ떆 ?섍린", on_click=reset_activity)

with explore_tab:
    if prediction is None:
        st.info(start_hint)
    else:
        graph, controls = st.columns([2.35, 1], gap="large")
        with graph, st.container(border=True):
            st.subheader("愿痢↔컪怨??꾩옱 吏곸꽑")
            if explore_tab.open:
                st.altair_chart(make_chart(slope), width="stretch", theme=None)
            st.caption("?몃줈?좎? 媛숈? x?먯꽌 ?덉륫媛믨낵 愿痢↔컪 ?ъ씠??嫄곕━?낅땲??")
        with controls, st.container(border=True):
            st.markdown("湲곗슱湲곕? 諛붽? ???먭낵 吏곸꽑 ?ъ씠??嫄곕━媛 ?대뼸寃??щ씪吏?붿? ?댄렣蹂댁꽭??")
            st.select_slider(
                "?꾩옱 湲곗슱湲?, options=SLOPES, value=slope,
                key="slope_control", on_change=update_slope,
            )
            st.markdown(f"?꾩옱 吏곸꽑 **킹 = {slope:g}x + {INTERCEPT}**")

if compare_tab.open:
    with compare_tab:
        if prediction is None:
            st.info(start_hint)
        else:
            graph, results = st.columns([2.35, 1], gap="large")
            with graph, st.container(border=True):
                st.subheader("泥??덉긽怨??꾩옱 吏곸꽑")
                st.altair_chart(make_chart(slope, prediction), width="stretch", theme=None)
                if slope == prediction:
                    st.caption("??湲곗슱湲곌? 媛숈븘 吏곸꽑??寃뱀퀜 蹂댁엯?덈떎. 2. 議곗옉?섍린?먯꽌 湲곗슱湲곕? 諛붽퓭 蹂댁꽭??")
            with results, st.container(border=True):
                first_error = squared_error(prediction)
                error = squared_error(slope)
                st.metric(f"泥??덉긽???ㅼ감 ?쒓낢??쨌 湲곗슱湲?{prediction:g}", f"{first_error:.2f}")
                st.metric(
                    f"?꾩옱 ?ㅼ감???쒓낢??쨌 湲곗슱湲?{slope:g}", f"{error:.2f}",
                    delta=f"{error - first_error:+.2f}", delta_color="inverse",
                )
                st.caption("蹂?붾웾? ?꾩옱 ?ㅼ감???쒓낢?⑹뿉??泥??덉긽???ㅼ감???쒓낢?⑹쓣 類 媛믪엯?덈떎.")

with explain_tab:
    if prediction is None:
        st.info(start_hint)
    elif slope == prediction:
        st.info("2. 議곗옉?섍린 ??뿉??泥??덉긽怨??ㅻⅨ 湲곗슱湲곕? 怨⑤씪 ??吏곸꽑??鍮꾧탳??蹂댁꽭??")
    else:
        with st.container(border=True):
            st.subheader("洹몃옒?꾨? 洹쇨굅濡??ㅻ챸?섍린")
            st.markdown(f"湲곗슱湲곕? **{prediction:g}**?먯꽌 **{slope:g}**濡?諛붽엥???뚮? ?ㅻ챸??蹂댁꽭??")
            st.markdown(
                "1. ?덉륫媛믪씠 愿痢↔컪????媛源뚯썙吏??먭낵 ??硫?댁쭊 ?먯쓣 李얠븘蹂댁꽭?? "
                "洹몃윴 ?먯씠 ?녿떎硫?洹??댁쑀瑜??ㅻ챸??蹂댁꽭??\n"
                "2. 媛??먯뿉??嫄곕━???쒓낢???대뼸寃??щ씪議뚮굹?? "
                "洹?蹂?붾뱾??諛뷀깢?쇰줈 ?ㅼ감???쒓낢?⑹씠 ?щ씪吏??댁쑀瑜??ㅻ챸??蹂댁꽭??"
            )

