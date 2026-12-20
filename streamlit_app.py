import math
import uuid
from html import escape

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


LAND_SIZE = 20
LAND_AREA = LAND_SIZE * LAND_SIZE
SHAPES = [
    "직사각형",
    "정사각형",
    "평행사변형",
    "삼각형",
    "마름모",
    "사다리꼴",
]
CATEGORIES = ["스릴", "가족", "편의", "휴식"]
CATEGORY_LABELS = {
    "스릴": "스릴 놀이기구",
    "가족": "가족·어린이",
    "편의": "먹거리·편의",
    "휴식": "휴식 정원",
}
CATEGORY_COLORS = {
    "스릴": "#FF6B6B",
    "가족": "#4ECDC4",
    "편의": "#FFB84D",
    "휴식": "#78C26D",
}
SHAPE_COLORS = {
    "직사각형": "#65B7FF",
    "정사각형": "#B38BFF",
    "평행사변형": "#51D6C5",
    "삼각형": "#FF8B78",
    "마름모": "#FFC857",
    "사다리꼴": "#F27EB5",
}
SHAPE_EMOJIS = {
    "직사각형": "🎠",
    "정사각형": "🎡",
    "평행사변형": "🎢",
    "삼각형": "🎪",
    "마름모": "💎",
    "사다리꼴": "🍭",
}
CATEGORY_EMOJIS = {
    "스릴": "🎢",
    "가족": "🎠",
    "편의": "🍿",
    "휴식": "🌷",
}

st.set_page_config(
    page_title="놀이공원 설계사",
    page_icon="🎡",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Jua&display=swap');
    :root {
        --parade-ink: #25345f;
        --parade-pink: #ff5f9e;
        --parade-yellow: #ffd447;
        --parade-blue: #58c8ff;
    }
    html, body, [class*="st-"], [data-testid], button, input, textarea, select {
        font-family: 'Jua', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif !important;
    }
    .stApp {
        background:
            linear-gradient(145deg, #fff1f7 0%, #fff9e8 34%, #eaf8ff 68%, #f5edff 100%);
        background-attachment: fixed;
        color: var(--parade-ink);
    }
    [data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stMainBlockContainer"] {
        background: transparent !important;
    }
    [data-testid="stMainBlockContainer"] { padding-top: 1.5rem; }
    [data-testid="stAppViewContainer"] {
        background:
            linear-gradient(125deg, #fff7a8 0%, #ffc5e7 22%, #bdeaff 48%, #d9c7ff 72%, #aaffca 100%) !important;
    }
    [data-testid="stTextInput"] input,
    [data-testid="stTextArea"] textarea,
    [data-testid="stNumberInput"] input {
        line-height: 1.35 !important;
        overflow: visible !important;
    }
    h1, h2, h3, h4 {
        color: var(--parade-ink);
        font-family: 'Jua', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif !important;
        letter-spacing: .015em;
        text-shadow: 0 2px 0 #fff, 0 4px 12px #e787b322;
    }
    [data-testid="stHeader"] { background: #fff8; }
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    [data-testid="stStatusWidget"],
    [data-testid="collapsedControl"] {
        display: none !important;
    }
    [data-baseweb="icon"],
    [data-baseweb="icon"] *,
    [class*="icon"][aria-label*="arrow"],
    [class*="icon"][title*="arrow"] {
        font-size: 0 !important;
    }
    [aria-label*="arrow_r"],
    [aria-label*="arrow_right"],
    [title*="arrow_r"],
    [title*="arrow_right"] {
        font-size: 0 !important;
        line-height: 0 !important;
    }
    [data-baseweb="icon"] svg,
    [class*="icon"][aria-label*="arrow"] svg,
    [class*="icon"][title*="arrow"] svg {
        font-size: initial !important;
    }
    [data-testid="stSidebar"] {
        background:
            linear-gradient(180deg, #ffe5f0 0%, #fff3d4 48%, #e5f7ff 100%);
        border-right: 3px solid #fff;
        box-shadow: 5px 0 22px #9256a014;
    }
    div[data-testid="stMetric"] {
        background:
            linear-gradient(145deg, #fff 0%, #fff3f9 52%, #f2faff 100%);
        border: 2px solid #fff;
        outline: 1px solid #f6cfe0;
        padding: 14px;
        border-radius: 21px;
        box-shadow: 0 6px 16px #b03b6d18, inset 0 -3px 0 #fff2d6;
        transition: transform .22s ease, box-shadow .22s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-4px) rotate(-.5deg);
        box-shadow: 0 10px 20px #b03b6d20;
    }
    div[data-testid="stAlert"] {
        border-radius: 18px;
        border: 2px solid #fff;
        box-shadow: 0 5px 14px #78487512;
    }
    div[data-baseweb="tab-list"] {
        gap: 9px;
        padding: 8px;
        border: 2px solid #fff;
        border-radius: 19px;
        background: linear-gradient(90deg, #ffe8f2, #fff8e4, #eaf8ff);
        box-shadow: 0 5px 18px #7f539510;
    }
    button[data-baseweb="tab"] {
        border-radius: 14px 14px 8px 8px;
        background: #fffdf9;
        border: 2px solid #fff;
        transition: transform .2s ease, background .2s ease;
    }
    button[data-baseweb="tab"]:hover { transform: translateY(-3px); background: #fff3f8; }
    button[data-baseweb="tab"][aria-selected="true"] {
        background: linear-gradient(120deg, #ff5f9e, #ff9a76 55%, #ffc04d);
        color: white;
        border-color: transparent;
        box-shadow: 0 4px 12px #f4699b55;
    }
    div.stButton > button, div.stDownloadButton > button {
        border-radius: 14px;
        border: 2px solid #fff;
        background: linear-gradient(115deg, #ff5f9e, #ff9e71 60%, #ffc04d);
        color: white;
        font-size: 1.02rem;
        box-shadow: 0 5px 0 #d7467d, 0 8px 16px #d7467d20;
        transition: transform .18s ease, box-shadow .18s ease, filter .18s ease;
    }
    div.stButton > button:hover, div.stDownloadButton > button:hover {
        transform: translateY(-3px) scale(1.015);
        box-shadow: 0 8px 0 #d7467d, 0 12px 20px #d7467d30;
        filter: saturate(1.12);
        color: white;
    }
    .parade-hero {
        position: relative;
        isolation: isolate;
        overflow: hidden;
        min-height: 275px;
        margin: 8px 0 22px;
        padding: 27px 32px 88px;
        border: 4px solid #fff;
        border-radius: 30px;
        color: #fff;
        background:
            radial-gradient(ellipse at 2% 100%, #54d9c680 0 16%, transparent 16.4%),
            radial-gradient(ellipse at 100% 100%, #ffd44788 0 19%, transparent 19.4%),
            radial-gradient(ellipse at 82% 10%, #fff7a8 0 6%, transparent 6.5%),
            linear-gradient(125deg, #5545b8 0%, #9a55be 40%, #ff659d 76%, #ff9a6b 100%);
        box-shadow: 0 14px 30px #744aa32b, inset 0 0 0 1px #ffffff80;
    }
    .parade-hero::before {
        content: "";
        position: absolute;
        z-index: -1;
        width: 230px;
        height: 230px;
        right: 7%;
        top: -135px;
        border: 18px solid #fff8bd55;
        border-radius: 50%;
        animation: ferris-turn 24s linear infinite;
    }
    .hero-characters {
        position: absolute;
        z-index: 2;
        inset: 0;
        overflow: hidden;
        pointer-events: none;
    }
    .hero-character, .hero-castle {
        position: absolute;
        filter: drop-shadow(0 5px 3px #43256b55);
        transform-origin: bottom center;
        user-select: none;
    }
    .hero-castle {
        right: 4%;
        top: 18px;
        font-size: 68px;
        animation: castle-bob 3.2s ease-in-out infinite alternate;
    }
    .hero-character.hero-fox {
        left: 6%;
        bottom: 82px;
        font-size: 44px;
        animation: hero-walk-left 7s ease-in-out infinite alternate;
    }
    .hero-character.hero-rabbit {
        right: 22%;
        bottom: 88px;
        font-size: 41px;
        animation: hero-hop 1.35s ease-in-out infinite;
    }
    .hero-character.hero-owl {
        right: 12%;
        top: 118px;
        font-size: 37px;
        animation: hero-fly 4.8s ease-in-out infinite alternate;
    }
    .parade-hero::after {
        content: "";
        position: absolute;
        z-index: -1;
        top: -50%;
        left: -45%;
        width: 34%;
        height: 200%;
        transform: rotate(22deg);
        background: linear-gradient(90deg, transparent, #ffffff27, transparent);
        animation: spotlight-sweep 8s ease-in-out infinite;
        pointer-events: none;
    }
    .parade-eyebrow {
        display: inline-block;
        position: relative;
        z-index: 3;
        padding: 6px 13px;
        border: 1px solid #ffffff80;
        border-radius: 999px;
        background: #ffffff20;
        font-size: 13px;
        font-weight: 900;
        letter-spacing: .08em;
        animation: badge-pop 3s ease-in-out infinite;
    }
    .parade-title {
        position: relative;
        z-index: 3;
        margin: 10px 0 4px;
        font-family: 'Jua', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif !important;
        font-size: clamp(32px, 5vw, 54px);
        line-height: 1.12;
        letter-spacing: .01em;
        text-shadow: 0 4px 0 #613c9b65, 0 8px 20px #301b6a45;
        max-width: 70%;
    }
    .parade-subtitle { position: relative; z-index: 3; margin: 0; max-width: 64%; font-size: 18px; color: #fff9ff; text-shadow: 0 2px 5px #44216c66; }
    .parade-confetti {
        position: absolute;
        top: 17px;
        right: 28%;
        font-size: 25px;
        animation: twinkle 2.2s ease-in-out infinite;
    }
    .parade-confetti.second { top: 90px; right: 8%; animation-delay: .6s; }
    .parade-confetti.third { top: 32px; right: 16%; animation-delay: 1.1s; }
    .parade-balloons {
        position: absolute;
        top: 16px;
        right: 4%;
        font-size: 31px;
        transform-origin: bottom center;
        animation: balloon-sway 3s ease-in-out infinite;
    }
    .parade-track {
        position: absolute;
        right: 0;
        bottom: 0;
        left: 0;
        height: 75px;
        overflow: hidden;
        border-top: 2px dashed #ffffff9c;
        background: linear-gradient(90deg, #ffffff20, #ffffff08, #ffffff20);
    }
    .parade-procession {
        display: flex;
        align-items: center;
        gap: 28px;
        width: max-content;
        height: 100%;
        padding-left: 100%;
        animation: parade-march 24s linear infinite;
    }
    .top-parade {
        position: relative;
        height: 76px;
        margin: 0 0 10px;
        overflow: hidden;
        border: 3px solid #fff;
        border-radius: 22px;
        background:
            linear-gradient(180deg, #78cdfa 0 58%, #70d49a 58% 100%);
        box-shadow: 0 7px 20px #65488630, inset 0 -5px 0 #ffffff55;
    }
    .top-parade::after {
        content: "";
        position: absolute;
        left: 0;
        right: 0;
        bottom: 0;
        height: 12px;
        background: repeating-linear-gradient(90deg, #fff1a8 0 18px, #ff79b7 18px 36px);
        opacity: .85;
    }
    .top-parade-track {
        display: flex;
        align-items: center;
        gap: 34px;
        width: max-content;
        height: 64px;
        padding-left: 100%;
        animation: top-parade-march 16s linear infinite;
    }
    .top-parade-character {
        display: inline-flex;
        align-items: flex-end;
        gap: 3px;
        font-size: 39px;
        filter: drop-shadow(0 4px 2px #374b7555);
        animation: top-character-bounce .75s ease-in-out infinite alternate;
    }
    .top-parade-character:nth-child(2n) { animation-delay: -.38s; }
    .top-parade-character small { font-size: 20px; }
    .parade-mascot {
        display: inline-flex;
        align-items: center;
        gap: 5px;
        font-size: 38px;
        filter: drop-shadow(0 4px 2px #492c7860);
        animation: mascot-bounce 1.1s ease-in-out infinite alternate;
    }
    .parade-mascot:nth-child(2n) { animation-delay: -.55s; }
    .parade-mascot:nth-child(3n) { animation-delay: -.25s; }
    .parade-mascot small { font-size: 21px; }
    div[data-testid="stExpander"] {
        overflow: hidden;
        border: 2px solid #fff !important;
        border-radius: 18px !important;
        background: linear-gradient(135deg, #ffffffdc, #fff3f8dc) !important;
        box-shadow: 0 5px 15px #70437812;
    }
    div[data-testid="stExpander"] summary { font-size: 1.04rem; }
    div[data-testid="stDataFrame"], div[data-testid="stTable"] {
        overflow: hidden;
        border: 2px solid #fff;
        border-radius: 18px;
        box-shadow: 0 6px 18px #70437812;
    }
    div[data-testid="stPlotlyChart"] {
        overflow: hidden;
        border: 4px solid #fff;
        border-radius: 20px;
        background: linear-gradient(145deg, #fff 0%, #fff17a 22%, #ffafe1 48%, #93efff 72%, #d6b6ff 100%);
        box-shadow: 0 0 8px #fff, 0 0 22px #ff42cd66, 0 8px 26px #65488645;
    }
    [data-testid="stPlotlyChart"] .modebar { display: none !important; }
    [data-testid="stPlotlyChart"] [class*="modebar"],
    [data-testid="stPlotlyChart"] [class*="modebar"] * {
        display: none !important;
    }
    .parade-lights {
        position: absolute;
        inset: auto 0 72px;
        height: 7px;
        background: repeating-linear-gradient(90deg, #ffe46b 0 10px, #fff 10px 21px, #69e2ff 21px 31px, #ff9cc5 31px 41px);
        box-shadow: 0 0 15px #fff5a8;
        animation: light-chase 1.5s linear infinite;
    }
    @keyframes ferris-turn { to { transform: rotate(360deg); } }
    @keyframes spotlight-sweep {
        0%, 15% { left: -45%; opacity: 0; }
        30% { opacity: 1; }
        68%, 100% { left: 125%; opacity: 0; }
    }
    @keyframes badge-pop { 0%, 100% { transform: rotate(-1deg) scale(1); } 50% { transform: rotate(1deg) scale(1.04); } }
    @keyframes twinkle { 0%, 100% { opacity: .55; transform: scale(.8) rotate(-12deg); } 50% { opacity: 1; transform: scale(1.25) rotate(14deg); } }
    @keyframes balloon-sway { 0%, 100% { transform: rotate(-8deg) translateY(0); } 50% { transform: rotate(9deg) translateY(-8px); } }
    @keyframes mascot-bounce { from { transform: translateY(4px) rotate(-5deg); } to { transform: translateY(-8px) rotate(5deg); } }
    @keyframes parade-march { from { transform: translateX(0); } to { transform: translateX(-100%); } }
    @keyframes top-parade-march { from { transform: translateX(0); } to { transform: translateX(-100%); } }
    @keyframes top-character-bounce { from { transform: translateY(3px) rotate(-4deg); } to { transform: translateY(-7px) rotate(4deg); } }
    @keyframes light-chase { to { background-position: 41px 0; } }
    @keyframes castle-bob { from { transform: translateY(2px) rotate(-1deg); } to { transform: translateY(-7px) rotate(1deg); } }
    @keyframes hero-walk-left { 0% { transform: translateX(0) rotate(-3deg); } 100% { transform: translateX(72px) rotate(3deg); } }
    @keyframes hero-hop { 0%, 100% { transform: translateY(0) rotate(-5deg); } 45% { transform: translateY(-18px) rotate(5deg); } }
    @keyframes hero-fly { 0% { transform: translate(-18px, 8px) rotate(-8deg); } 100% { transform: translate(28px, -12px) rotate(8deg); } }
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: .01ms !important;
            animation-iteration-count: 1 !important;
            scroll-behavior: auto !important;
            transition-duration: .01ms !important;
        }
    }
    @media (max-width: 640px) {
        .parade-hero { min-height: 255px; padding: 21px 19px 82px; border-radius: 22px; }
        .parade-subtitle { max-width: 80%; font-size: 14px; }
        .parade-balloons { right: 3%; font-size: 24px; }
        .parade-mascot { font-size: 32px; }
        div[data-baseweb="tab-list"] { gap: 4px; padding: 5px; }
        button[data-baseweb="tab"] { padding: 5px 7px; font-size: .82rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def polygon_area(points):
    """Return a polygon's area using the shoelace formula."""
    return abs(
        sum(
            points[i][0] * points[(i + 1) % len(points)][1]
            - points[(i + 1) % len(points)][0] * points[i][1]
            for i in range(len(points))
        )
    ) / 2


def polygon_perimeter(points):
    return sum(
        math.dist(points[i], points[(i + 1) % len(points)])
        for i in range(len(points))
    )


PERIMETER_SHAPES = {"정사각형", "직사각형", "삼각형"}


def triangle_side_lengths(params):
    base = params["밑변"]
    height = params["높이"]
    apex = params["꼭짓점 위치"]
    return (
        math.sqrt(apex ** 2 + height ** 2),
        math.sqrt((base - apex) ** 2 + height ** 2),
    )


def shape_points(shape, params):
    if shape == "직사각형":
        return [
            (0, 0),
            (params["가로"], 0),
            (params["가로"], params["세로"]),
            (0, params["세로"]),
        ]
    if shape == "정사각형":
        side = params["한 변"]
        return [(0, 0), (side, 0), (side, side), (0, side)]
    if shape == "평행사변형":
        base, height, slant = params["밑변"], params["높이"], 2
        return [(0, 0), (base, 0), (base + slant, height), (slant, height)]
    if shape == "삼각형":
        return [
            (0, 0),
            (params["밑변"], 0),
            (params["꼭짓점 위치"], params["높이"]),
        ]
    if shape == "마름모":
        diagonal_x, diagonal_y = params["가로 대각선"], params["세로 대각선"]
        return [
            (diagonal_x / 2, 0),
            (diagonal_x, diagonal_y / 2),
            (diagonal_x / 2, diagonal_y),
            (0, diagonal_y / 2),
        ]
    if shape == "사다리꼴":
        bottom, top, height, offset = (
            params["아랫변"],
            params["윗변"],
            params["높이"],
            params["윗변 시작 위치"],
        )
        return [(0, 0), (bottom, 0), (offset + top, height), (offset, height)]
    raise ValueError(f"지원하지 않는 도형입니다: {shape}")


def rotated_points(shape, params, rotation=0):
    points = shape_points(shape, params)
    turns = (rotation // 90) % 4
    for _ in range(turns):
        points = [(y, -x) for x, y in points]
    min_x = min(x for x, _ in points)
    min_y = min(y for _, y in points)
    return [(x - min_x, y - min_y) for x, y in points]


def placed_points(facility):
    return [
        (x + facility["x"], y + facility["y"])
        for x, y in rotated_points(
            facility["shape"], facility["params"], facility.get("rotation", 0)
        )
    ]


def polygons_overlap(first, second, epsilon=1e-9):
    """SAT test for positive-area overlap; edge-touching is allowed."""
    for polygon in (first, second):
        for index, point in enumerate(polygon):
            next_point = polygon[(index + 1) % len(polygon)]
            axis = (-(next_point[1] - point[1]), next_point[0] - point[0])
            first_projection = [x * axis[0] + y * axis[1] for x, y in first]
            second_projection = [x * axis[0] + y * axis[1] for x, y in second]
            if (
                max(first_projection) <= min(second_projection) + epsilon
                or max(second_projection) <= min(first_projection) + epsilon
            ):
                return False
    return True


def segment_intersection_x(first_a, first_b, second_a, second_b):
    """Return the x-coordinate of a segment intersection, if it exists."""
    ax, ay = first_a
    bx, by = first_b
    cx, cy = second_a
    dx, dy = second_b
    rx, ry = bx - ax, by - ay
    sx, sy = dx - cx, dy - cy
    denominator = rx * sy - ry * sx
    if abs(denominator) < 1e-10:
        return None
    t = ((cx - ax) * sy - (cy - ay) * sx) / denominator
    u = ((cx - ax) * ry - (cy - ay) * rx) / denominator
    if -1e-10 <= t <= 1 + 1e-10 and -1e-10 <= u <= 1 + 1e-10:
        return ax + t * rx
    return None


def vertical_union_length(polygons, x):
    intervals = []
    for polygon in polygons:
        intersections = []
        for index, point in enumerate(polygon):
            next_point = polygon[(index + 1) % len(polygon)]
            x1, y1 = point
            x2, y2 = next_point
            if abs(x2 - x1) < 1e-10 or x < min(x1, x2) - 1e-9 or x > max(x1, x2) + 1e-9:
                continue
            ratio = (x - x1) / (x2 - x1)
            intersections.append(y1 + ratio * (y2 - y1))
        if len(intersections) >= 2:
            intervals.append((min(intersections), max(intersections)))

    if not intervals:
        return 0.0
    intervals.sort()
    total = 0.0
    start, end = intervals[0]
    for next_start, next_end in intervals[1:]:
        if next_start <= end + 1e-9:
            end = max(end, next_end)
        else:
            total += end - start
            start, end = next_start, next_end
    return total + end - start


def union_area(polygons):
    """Calculate the union area of convex facility polygons without double-counting."""
    if not polygons:
        return 0.0
    x_breaks = [x for polygon in polygons for x, _ in polygon]
    for first_index, first in enumerate(polygons):
        for second in polygons[first_index + 1 :]:
            for first_edge, point in enumerate(first):
                first_next = first[(first_edge + 1) % len(first)]
                for second_edge, other_point in enumerate(second):
                    other_next = second[(second_edge + 1) % len(second)]
                    crossing_x = segment_intersection_x(
                        point, first_next, other_point, other_next
                    )
                    if crossing_x is not None:
                        x_breaks.append(crossing_x)
    x_breaks = sorted(x_breaks)
    unique_breaks = []
    for value in x_breaks:
        if not unique_breaks or abs(value - unique_breaks[-1]) > 1e-8:
            unique_breaks.append(value)
    area = 0.0
    for left, right in zip(unique_breaks, unique_breaks[1:]):
        width = right - left
        if width > 1e-10:
            left_length = vertical_union_length(polygons, left)
            right_length = vertical_union_length(polygons, right)
            area += width * (left_length + right_length) / 2
    return area


def shape_formula(shape, params):
    if shape == "직사각형":
        return (
            f"넓이 = 가로 × 세로 = {params['가로']} × {params['세로']}",
            f"둘레 = (가로 + 세로) × 2 = ({params['가로']} + {params['세로']}) × 2",
            "직사각형은 같은 변이 마주 보고 있어요. 가로와 세로를 곱해 넓이를 구하고, 두 변의 길이를 더해 2배 해요.",
        )
    if shape == "정사각형":
        return (
            f"넓이 = 한 변 × 한 변 = {params['한 변']} × {params['한 변']}",
            f"둘레 = 한 변 × 4 = {params['한 변']} × 4",
            "정사각형은 네 변의 길이가 모두 같아요. 한 변으로 네 변을 만들 수 있어요.",
        )
    if shape == "평행사변형":
        return (
            f"넓이 = 밑변 × 높이 = {params['밑변']} × {params['높이']}",
            "둘레는 이 도형에서 계산하지 않아요.",
            "한쪽 삼각형을 잘라 반대편에 붙이면 직사각형이 돼요.",
        )
    if shape == "삼각형":
        left_side, right_side = triangle_side_lengths(params)
        return (
            f"넓이 = 밑변 × 높이 ÷ 2 = {params['밑변']} × {params['높이']} ÷ 2",
            f"둘레 = 밑변 + 두 옆변 = {params['밑변']} + {left_side:.2f} + {right_side:.2f}",
            f"두 옆변의 길이는 높이와 꼭짓점 위치로 계산해요: 왼쪽 옆변 √({params['꼭짓점 위치']}² + {params['높이']}²) = {left_side:.2f}, 오른쪽 옆변 √({params['밑변']} - {params['꼭짓점 위치']})² + {params['높이']}² = {right_side:.2f}.",
        )
    if shape == "마름모":
        return (
            f"넓이 = 가로 대각선 × 세로 대각선 ÷ 2 = {params['가로 대각선']} × {params['세로 대각선']} ÷ 2",
            "둘레는 이 도형에서 계산하지 않아요.",
            "두 대각선이 마름모를 네 조각으로 나눠요. 대각선을 곱한 뒤 2로 나누면 넓이가 돼요.",
        )
    return (
        f"넓이 = (윗변 + 아랫변) × 높이 ÷ 2 = ({params['윗변']} + {params['아랫변']}) × {params['높이']} ÷ 2",
        "둘레는 이 도형에서 계산하지 않아요.",
        "사다리꼴 두 개를 뒤집어 붙이면 평행사변형이 돼요. 평행한 두 변을 더하고 높이를 곱한 뒤 2로 나눠요.",
    )


def parameter_inputs(prefix, shape, initial=None):
    initial = initial or {}

    def number(label, default, minimum, maximum, step=1):
        return st.number_input(
            label,
            min_value=minimum,
            max_value=maximum,
            value=initial.get(label, default),
            step=step,
            key=f"{prefix}_{label}",
        )

    if shape == "직사각형":
        return {
            "가로": number("가로", 6, 1, 20),
            "세로": number("세로", 4, 1, 20),
        }
    if shape == "정사각형":
        return {"한 변": number("한 변", 5, 1, 20)}
    if shape == "평행사변형":
        base = number("밑변", 6, 1, 18)
        height = number("높이", 4, 1, 20)
        return {
            "밑변": base,
            "높이": height,
        }
    if shape == "삼각형":
        base = number("밑변", 8, 2, 20)
        height = number("높이", 6, 1, 20)
        return {
            "밑변": base,
            "높이": height,
            "꼭짓점 위치": number(
                "꼭짓점 위치", max(1, int(base) // 2), 1, int(base) - 1
            ),
        }
    if shape == "마름모":
        return {
            "가로 대각선": number("가로 대각선", 8, 2, 20),
            "세로 대각선": number("세로 대각선", 6, 2, 20),
        }
    bottom = number("아랫변", 8, 1, 20)
    top = number("윗변", 4, 1, 20)
    return {
        "아랫변": bottom,
        "윗변": top,
        "높이": number("높이", 4, 1, 20),
        "윗변 시작 위치": number("윗변 시작 위치", 1, 0, 10),
    }


def make_preview_figure(shape, params, split_lines=False):
    points = shape_points(shape, params)
    max_x = max(x for x, _ in points)
    max_y = max(y for _, y in points)
    center_x = sum(x for x, _ in points) / len(points)
    center_y = sum(y for _, y in points) / len(points)
    shape_color = SHAPE_COLORS[shape]
    fig = go.Figure()
    closed = points + [points[0]]
    fig.add_trace(
        go.Scatter(
            x=[point[0] for point in closed],
            y=[point[1] for point in closed],
            mode="lines",
            fill="toself",
            fillcolor=shape_color + "55",
            line={"color": shape_color, "width": 5},
            name=shape,
            hovertemplate="(%{x:.1f}, %{y:.1f})<extra></extra>",
        )
    )
    if split_lines:
        lines = []
        if shape == "삼각형":
            lines = [
                ((params["밑변"] / 2, 0), (params["꼭짓점 위치"], params["높이"]))
            ]
        elif shape == "마름모":
            lines = [
                ((0, params["세로 대각선"] / 2), (params["가로 대각선"], params["세로 대각선"] / 2)),
                ((params["가로 대각선"] / 2, 0), (params["가로 대각선"] / 2, params["세로 대각선"])),
            ]
        elif shape == "평행사변형":
            lines = [
                ((2, 0), (2, params["높이"])),
                ((params["밑변"], 0), (params["밑변"], params["높이"])),
            ]
        elif shape == "사다리꼴":
            lines = [
                ((params["윗변 시작 위치"], 0), (params["윗변 시작 위치"], params["높이"])),
                ((params["윗변 시작 위치"] + params["윗변"], 0), (params["윗변 시작 위치"] + params["윗변"], params["높이"])),
            ]
        for start, end in lines:
            fig.add_shape(
                type="line",
                x0=start[0],
                y0=start[1],
                x1=end[0],
                y1=end[1],
                line={"color": "#E4572E", "width": 2, "dash": "dash"},
            )
    fig.add_trace(
        go.Scatter(
            x=[point[0] for point in points],
            y=[point[1] for point in points],
            mode="markers",
            marker={
                "size": 10,
                "color": "#fff",
                "line": {"color": shape_color, "width": 3},
                "symbol": "circle",
            },
            showlegend=False,
            hoverinfo="skip",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[center_x],
            y=[center_y],
            mode="text",
            text=[SHAPE_EMOJIS[shape]],
            textfont={"size": 31},
            showlegend=False,
            hoverinfo="skip",
        )
    )
    fig.update_layout(
        height=330,
        margin={"l": 8, "r": 8, "t": 28, "b": 8},
        showlegend=False,
        xaxis={"range": [-0.5, max_x + 1], "dtick": 1, "title": "칸 (m)", "gridcolor": "#eadfed", "zerolinecolor": "#e9cfe0"},
        yaxis={"range": [-0.5, max_y + 1], "dtick": 1, "title": "칸 (m)", "gridcolor": "#eadfed", "zerolinecolor": "#e9cfe0", "scaleanchor": "x", "scaleratio": 1},
        plot_bgcolor="#fffafc",
        paper_bgcolor="rgba(0,0,0,0)",
    )
    return fig


def make_land_figure(facilities):
    fig = go.Figure()
    label_positions = []
    for x in range(LAND_SIZE + 1):
        fig.add_shape(
            type="line",
            x0=x,
            y0=0,
            x1=x,
            y1=LAND_SIZE,
            line={"color": "#DCE6EF", "width": 1},
            layer="below",
        )
    for y in range(LAND_SIZE + 1):
        fig.add_shape(
            type="line",
            x0=0,
            y0=y,
            x1=LAND_SIZE,
            y1=y,
            line={"color": "#DCE6EF", "width": 1},
            layer="below",
        )
    fig.add_shape(
        type="rect",
        x0=0,
        y0=0,
        x1=LAND_SIZE,
        y1=LAND_SIZE,
        line={"color": "#8861A9", "width": 4},
        fillcolor="rgba(255,255,255,0.44)",
    )
    for facility in facilities:
        points = placed_points(facility)
        closed = points + [points[0]]
        category_color = CATEGORY_COLORS[facility["category"]]
        shape_color = SHAPE_COLORS[facility["shape"]]
        fig.add_trace(
            go.Scatter(
                x=[point[0] for point in closed],
                y=[point[1] for point in closed],
                mode="lines",
                fill="toself",
                fillcolor=category_color + "78",
                line={"color": shape_color, "width": 4},
                name=facility["name"],
                text=[
                    f"{facility['name']}<br>{facility['shape']}<br>"
                    f"넓이 {facility['area']:g} m² · 울타리 {facility['perimeter']:.1f} m"
                ]
                * len(closed),
                hovertemplate="%{text}<extra></extra>",
            )
        )
        center_x = sum(x for x, _ in points) / len(points)
        center_y = sum(y for _, y in points) / len(points)
        label_x = center_x
        label_y = center_y - 0.18
        for previous_x, previous_y in label_positions:
            if math.dist((label_x, label_y), (previous_x, previous_y)) < 2.4:
                label_y = max(0.8, previous_y - 1.35)
        label_positions.append((label_x, label_y))
        fig.add_annotation(
            x=label_x,
            y=label_y,
            text=(
                SHAPE_EMOJIS[facility["shape"]]
                + " "
                + CATEGORY_EMOJIS[facility["category"]]
                + "<br><b>"
                + escape(str(facility["name"]))
                + "</b>"
            ),
            showarrow=False,
            align="center",
            bgcolor="rgba(255,255,255,0.94)",
            bordercolor=category_color,
            borderwidth=2,
            borderpad=3,
            font={"size": 11, "color": "#38274f", "family": "Jua, sans-serif"},
        )
    fig.update_layout(
        height=720,
        margin={"l": 8, "r": 8, "t": 20, "b": 8},
        xaxis={"range": [0, LAND_SIZE], "dtick": 1, "title": "가로 위치 (m)", "gridcolor": "#e7dcec", "zerolinecolor": "#d6c3e3"},
        yaxis={"range": [0, LAND_SIZE], "dtick": 1, "title": "세로 위치 (m)", "gridcolor": "#e7dcec", "zerolinecolor": "#d6c3e3", "scaleanchor": "x", "scaleratio": 1},
        plot_bgcolor="#fffafc",
        paper_bgcolor="rgba(0,0,0,0)",
        legend={"orientation": "h", "y": 1.02},
    )
    return fig


def facility_checks(facilities):
    polygons = [placed_points(item) for item in facilities]
    out_of_bounds = []
    overlaps = []
    for index, (facility, polygon) in enumerate(zip(facilities, polygons)):
        if any(
            x < -1e-9 or y < -1e-9 or x > LAND_SIZE + 1e-9 or y > LAND_SIZE + 1e-9
            for x, y in polygon
        ):
            out_of_bounds.append(facility["name"])
        for other_index in range(index):
            if polygons_overlap(polygon, polygons[other_index]):
                overlaps.append((facility["name"], facilities[other_index]["name"]))
    return polygons, out_of_bounds, overlaps


def load_facility_for_edit(facility):
    st.session_state["edit_id"] = facility["id"]
    st.session_state["draft_shape"] = facility["shape"]
    st.session_state["facility_name"] = facility["name"]
    st.session_state["facility_category"] = facility["category"]
    st.session_state["verification"] = None
    for key, value in facility["params"].items():
        st.session_state[f"edit_{key}"] = value
    st.session_state["draft_rotation"] = facility.get("rotation", 0)


def rotate_facility(facility_id):
    for facility in st.session_state["facilities"]:
        if facility["id"] == facility_id:
            facility["rotation"] = (facility.get("rotation", 0) + 90) % 360
            break


def delete_facility(facility_id):
    st.session_state["facilities"] = [
        item for item in st.session_state["facilities"] if item["id"] != facility_id
    ]
    if st.session_state.get("edit_id") == facility_id:
        st.session_state["edit_id"] = None


def current_mission():
    choice = st.session_state.get("mission", "기본 미션")
    if choice == "심화 미션":
        return {
            "utilization": (60, 75),
            "categories": CATEGORIES,
            "shape_count": 4,
            "perimeter": 120,
            "remaining": (100, 160),
        }
    if choice == "교사 추가 돌발 미션":
        return {
            "utilization": st.session_state.get("teacher_utilization", (40, 85)),
            "categories": st.session_state.get("teacher_categories", CATEGORIES),
            "shape_count": st.session_state.get("teacher_shape_count", 3),
            "perimeter": st.session_state.get("teacher_perimeter", 140),
            "remaining": st.session_state.get("teacher_remaining"),
        }
    return {
        "utilization": (50, 80),
        "categories": CATEGORIES,
        "shape_count": 3,
        "perimeter": 140,
        "remaining": None,
    }


def add_check(label, passed, detail):
    icon = "✅" if passed else "⚠️"
    st.sidebar.write(f"{icon} **{label}**")
    st.sidebar.caption(detail)


if "facilities" not in st.session_state:
    st.session_state.facilities = []
if "edit_id" not in st.session_state:
    st.session_state.edit_id = None
if "verification" not in st.session_state:
    st.session_state.verification = None
if "mission" not in st.session_state:
    st.session_state.mission = "기본 미션"
if "park_name" not in st.session_state:
    st.session_state.park_name = "꿈꾸는 수학랜드"
if "designer_name" not in st.session_state:
    st.session_state.designer_name = "구세현"
if "facility_name" not in st.session_state:
    st.session_state.facility_name = ""
if "strategy" not in st.session_state:
    st.session_state.strategy = ""


with st.sidebar:
    st.title("🎟️ 설계사 프로필")
    st.text_input("설계사 이름", key="designer_name")
    st.text_input("놀이공원 이름", key="park_name")
    st.selectbox(
        "오늘의 미션",
        ["기본 미션", "심화 미션", "교사 추가 돌발 미션"],
        key="mission",
    )
    if st.session_state.mission == "교사 추가 돌발 미션":
        st.markdown("#### 돌발 조건 직접 정하기")
        st.slider("활용률 범위 (%)", 20, 95, (40, 85), key="teacher_utilization")
        st.multiselect(
            "필수 시설 종류",
            CATEGORIES,
            default=CATEGORIES,
            key="teacher_categories",
        )
        st.slider("다른 도형 종류 최소", 1, 6, 3, key="teacher_shape_count")
        st.slider("울타리 최대 길이 (m)", 40, 240, 140, key="teacher_perimeter")
        st.checkbox("남은 땅 넓이 조건도 추가", key="teacher_use_remaining")
        if st.session_state.teacher_use_remaining:
            st.slider("남은 땅 넓이 범위 (m²)", 20, 360, (80, 200), key="teacher_remaining_range")

    mission = current_mission()
    if st.session_state.mission == "교사 추가 돌발 미션" and st.session_state.get("teacher_use_remaining"):
        mission["remaining"] = st.session_state.get("teacher_remaining_range", (80, 200))

    geometries, out_of_bounds, collisions = facility_checks(st.session_state.facilities)
    occupied_area = union_area(geometries)
    remaining_area = max(0.0, LAND_AREA - occupied_area)
    utilization = occupied_area / LAND_AREA * 100
    fence_length = sum(item.get("perimeter", 0) for item in st.session_state.facilities)

    st.markdown("---")
    st.subheader("📊 실시간 설계 현황")
    st.metric("전체 부지", f"{LAND_AREA} m²", "20 × 20 m")
    st.metric("사용 중인 넓이", f"{occupied_area:.1f} m²")
    st.metric("남은 부지", f"{remaining_area:.1f} m²")
    st.metric("부지 활용률", f"{utilization:.1f}%")
    st.metric("총 안전 울타리", f"{fence_length:.1f} m")

    st.markdown("---")
    st.subheader("🧭 미션 체크리스트")
    min_util, max_util = mission["utilization"]
    add_check(
        "부지 활용률",
        min_util <= utilization <= max_util,
        f"{min_util}~{max_util}% 목표 · 현재 {utilization:.1f}%"
        if utilization < min_util or utilization > max_util
        else f"현재 {utilization:.1f}%로 목표 범위 안이에요.",
    )
    categories_present = {item["category"] for item in st.session_state.facilities}
    missing_categories = [
        CATEGORY_LABELS[category]
        for category in mission["categories"]
        if category not in categories_present
    ]
    add_check(
        "필수 시설 종류",
        not missing_categories,
        "모든 종류가 있어요!" if not missing_categories else "아직 필요: " + ", ".join(missing_categories),
    )
    distinct_shapes = {item["shape"] for item in st.session_state.facilities}
    shape_count = mission["shape_count"]
    add_check(
        "다각형 종류",
        len(distinct_shapes) >= shape_count,
        f"{shape_count}종류 이상 · 현재 {len(distinct_shapes)}종류",
    )
    add_check(
        "울타리 길이",
        fence_length <= mission["perimeter"],
        f"{mission['perimeter']}m 이하 · 현재 {fence_length:.1f}m"
        if fence_length <= mission["perimeter"]
        else f"{fence_length - mission['perimeter']:.1f}m 줄여야 해요. (기준 {mission['perimeter']}m)",
    )
    if mission["remaining"] is not None:
        min_remaining, max_remaining = mission["remaining"]
        add_check(
            "남은 부지 넓이",
            min_remaining <= remaining_area <= max_remaining,
            f"{min_remaining}~{max_remaining}m² 목표 · 현재 {remaining_area:.1f}m²",
        )
    add_check(
        "배치 겹침·경계",
        not collisions and not out_of_bounds,
        "겹침이나 경계 이탈이 없어요."
        if not collisions and not out_of_bounds
        else f"겹침 {len(collisions)}곳 · 경계 밖 {len(out_of_bounds)}개",
    )


st.markdown(
    """
    <div class="top-parade" aria-label="맨 위에서 움직이는 퍼레이드 캐릭터">
      <div class="top-parade-track" aria-hidden="true">
        <span class="top-parade-character">🦊<small>🎺</small></span>
        <span class="top-parade-character">🐰<small>🎈</small></span>
        <span class="top-parade-character">🐻<small>🥁</small></span>
        <span class="top-parade-character">🦉<small>🎉</small></span>
        <span class="top-parade-character">🐼<small>🎺</small></span>
        <span class="top-parade-character">🦊<small>🎺</small></span>
        <span class="top-parade-character">🐰<small>🎈</small></span>
        <span class="top-parade-character">🐻<small>🥁</small></span>
        <span class="top-parade-character">🦉<small>🎉</small></span>
        <span class="top-parade-character">🐼<small>🎺</small></span>
      </div>
    </div>
    <section class="parade-hero" aria-label="놀이공원 퍼레이드 환영 배너">
      <div class="hero-characters" aria-hidden="true">
        <span class="hero-castle">🏰</span>
        <span class="hero-character hero-fox">🦊</span>
        <span class="hero-character hero-rabbit">🐰</span>
        <span class="hero-character hero-owl">🦉</span>
      </div>
      <span class="parade-eyebrow">WELCOME TO THE MATH PARADE · 오늘의 꼬마 설계사</span>
      <div class="parade-title">🎡 놀이공원 설계사</div>
      <p class="parade-subtitle">반짝이는 퍼레이드와 함께, 넓이로 공간을 설계하고 둘레로 울타리를 만들어요!</p>
      <span class="parade-confetti" aria-hidden="true">✨</span>
      <span class="parade-confetti second" aria-hidden="true">⭐</span>
      <span class="parade-confetti third" aria-hidden="true">🎊</span>
      <span class="parade-balloons" aria-hidden="true">🎈🎈</span>
      <div class="parade-track" aria-hidden="true">
        <div class="parade-procession">
          <span class="parade-mascot">🦊<small>🎺</small></span>
          <span class="parade-mascot">🐻<small>🎈</small></span>
          <span class="parade-mascot">🐰<small>🥁</small></span>
          <span class="parade-mascot">🐸<small>🎉</small></span>
          <span class="parade-mascot">🐼<small>🎺</small></span>
          <span class="parade-mascot">🦊<small>🎺</small></span>
          <span class="parade-mascot">🐻<small>🎈</small></span>
          <span class="parade-mascot">🐰<small>🥁</small></span>
          <span class="parade-mascot">🐸<small>🎉</small></span>
          <span class="parade-mascot">🐼<small>🎺</small></span>
        </div>
        <div class="parade-lights"></div>
      </div>
    </section>
    """,
    unsafe_allow_html=True,
)
tabs = st.tabs(
    [
        "① 미션 및 부지 탐색",
        "② 도형 선택 및 계산 검증",
        "③ 공간 배치 & 수정",
        "④ 효율 분석",
    ]
)


with tabs[0]:
    st.header("미션을 확인하고 도형을 탐구해요")
    mission_text = {
        "기본 미션": "네 가지 시설을 하나씩 만들고, 도형 3종류 이상을 사용해 활용률 50~80%를 맞춰요. 울타리는 140m 이하로!",
        "심화 미션": "활용률 60~75%, 도형 4종류 이상, 울타리 120m 이하를 달성하고 남은 땅을 100~160m²로 맞춰요.",
        "교사 추가 돌발 미션": "왼쪽 설정에서 선생님이 정한 활용률·시설 종류·도형·울타리 조건을 모두 해결해요.",
    }
    st.info("🎯 " + mission_text[st.session_state.mission])
    st.markdown(
        "**부지 크기:** 20m × 20m = 400m²  ·  "
        "**격자 한 칸:** 가로 1m × 세로 1m = 1m²"
    )
    st.caption(
        "넓이는 시설이 차지하는 땅과 남은 공간을 계산할 때 써요. "
        "둘레는 시설을 한 바퀴 두르는 안전 울타리 길이를 계산할 때 써요."
    )
    st.plotly_chart(
        make_land_figure(st.session_state.facilities),
        width="stretch",
        key="explore_land",
        config={"displayModeBar": False, "scrollZoom": True, "displaylogo": False},
    )

    st.subheader("🧮 도형 계산 연습장")
    quiz_shape = st.selectbox("연습할 도형", SHAPES, key="quiz_shape")
    with st.expander("도형 크기 정하기", expanded=True):
        quiz_params = parameter_inputs("quiz", quiz_shape)
    if quiz_shape == "삼각형":
        left_side, right_side = triangle_side_lengths(quiz_params)
        st.caption(
            f"삼각형의 옆변은 왼쪽 {left_side:.2f}m, 오른쪽 {right_side:.2f}m예요."
        )
    quiz_points = shape_points(quiz_shape, quiz_params)
    quiz_area = polygon_area(quiz_points)
    quiz_perimeter = polygon_perimeter(quiz_points)
    formula_area, formula_perimeter, formula_hint = shape_formula(quiz_shape, quiz_params)
    quiz_left, quiz_right = st.columns(2)
    with quiz_left:
        student_area = st.number_input(
            "내가 계산한 넓이 (m²)", min_value=0.0, value=0.0, step=1.0, key="quiz_answer_area"
        )
        student_perimeter = 0.0
        if quiz_shape in PERIMETER_SHAPES:
            student_perimeter = st.number_input(
                "내가 계산한 둘레 (m)", min_value=0.0, value=0.0, step=1.0, key="quiz_answer_perimeter"
            )
        if st.button("연습 답 확인하기", key="quiz_check"):
            area_ok = math.isclose(student_area, quiz_area, abs_tol=0.02)
            perimeter_ok = quiz_shape not in PERIMETER_SHAPES or math.isclose(
                student_perimeter, quiz_perimeter, abs_tol=0.02
            )
            if area_ok and perimeter_ok:
                st.success("계산이 맞아요! 넓이를 정확히 구했네요. 🎉")
            else:
                st.warning(
                    f"다시 한 번 생각해 봐요. 넓이는 {'맞았어요' if area_ok else '아직 달라요'}, "
                    + (
                        f"둘레는 {'맞았어요' if perimeter_ok else '아직 달라요'}."
                        if quiz_shape in PERIMETER_SHAPES
                        else "이 도형은 넓이만 계산해요."
                    )
                )
                st.caption(
                    f"정답 확인: 넓이 {quiz_area:g}m²"
                    + (
                        f" · 둘레 {quiz_perimeter:.2f}m"
                        if quiz_shape in PERIMETER_SHAPES
                        else ""
                    )
                )
    with quiz_right:
        st.plotly_chart(
            make_preview_figure(quiz_shape, quiz_params),
            width="stretch",
            key="practice_preview",
            config={"displayModeBar": False, "scrollZoom": True, "displaylogo": False},
        )
    if st.button("공식 및 분할 힌트 보기", key="quiz_hint"):
        st.info(
            formula_area
            + (
                "\n\n" + formula_perimeter
                if quiz_shape in PERIMETER_SHAPES
                else ""
            )
            + "\n\n"
            + formula_hint
        )

    st.subheader("🔍 같은 넓이, 다른 둘레 비교 실험실")
    st.write("둘레를 계산하는 도형 중 넓이가 모두 **24m²**인 도형들을 비교해요.")
    comparison = [
        ("직사각형", {"가로": 6, "세로": 4}),
        ("삼각형", {"밑변": 8, "높이": 6, "꼭짓점 위치": 4}),
    ]
    comparison_rows = [
        {
            "도형": shape,
            "넓이 (m²)": polygon_area(shape_points(shape, params)),
            "울타리 둘레 (m)": polygon_perimeter(shape_points(shape, params)),
        }
        for shape, params in comparison
    ]
    comparison_df = pd.DataFrame(comparison_rows).set_index("도형")
    st.dataframe(comparison_df.style.format(precision=1), width="stretch")
    st.bar_chart(comparison_df[["울타리 둘레 (m)"]], color="#FF8066")
    st.caption("삼각형을 하나 더 붙여 같은 넓이의 직사각형으로 바꾸어 보면, 둘레가 더 길 수 있다는 것을 확인할 수 있어요.")


with tabs[1]:
    st.header("도형을 고르고, 계산을 확인한 뒤 시설로 만들어요")
    st.write("내가 먼저 넓이와 둘레를 계산해 입력하고, 정답 확인을 통과하면 부지에 추가할 수 있어요.")
    if st.session_state.edit_id:
        st.info("수정 모드예요. 내용을 바꾼 뒤 계산 확인과 저장을 다시 해 주세요.")
        if st.button("새 시설 만들기로 전환", key="cancel_edit"):
            st.session_state.edit_id = None
            st.session_state.verification = None
            st.session_state.facility_name = ""
            st.rerun()

    info_col, preview_col = st.columns([1, 1])
    with info_col:
        facility_name = st.text_input("시설 이름", key="facility_name")
        category = st.selectbox("시설 종류", CATEGORIES, key="facility_category")
        shape = st.selectbox("다각형 종류", SHAPES, key="draft_shape")
        params = parameter_inputs("edit", shape)
        if shape == "삼각형":
            left_side, right_side = triangle_side_lengths(params)
            st.caption(
                f"삼각형의 옆변은 왼쪽 {left_side:.2f}m, 오른쪽 {right_side:.2f}m예요."
            )
        answer_area = st.number_input(
            "내가 계산한 넓이 (m²)",
            min_value=0.0,
            value=0.0,
            step=1.0,
            key="draft_answer_area",
        )
        answer_perimeter = 0.0
        if shape in PERIMETER_SHAPES:
            answer_perimeter = st.number_input(
                "내가 계산한 둘레 (m)",
                min_value=0.0,
                value=0.0,
                step=1.0,
                key="draft_answer_perimeter",
            )
        draft_points = shape_points(shape, params)
        correct_area = polygon_area(draft_points)
        correct_perimeter = polygon_perimeter(draft_points)
        formula_area, formula_perimeter, formula_hint = shape_formula(shape, params)
        signature = (
            shape,
            tuple(sorted(params.items())),
            round(answer_area, 3),
            round(answer_perimeter, 3),
        )
        if st.button("계산 확인하기", type="primary", key="verify_draft"):
            area_correct = math.isclose(answer_area, correct_area, abs_tol=0.02)
            perimeter_correct = shape not in PERIMETER_SHAPES or math.isclose(
                answer_perimeter, correct_perimeter, abs_tol=0.02
            )
            st.session_state.verification = (
                signature,
                area_correct and perimeter_correct,
            )
            st.session_state["verified_area_correct"] = area_correct
            st.session_state["verified_perimeter_correct"] = perimeter_correct

        verification = st.session_state.get("verification")
        verified = verification == (signature, True)
        if verification and verification[0] == signature:
            if verified:
                st.success("계산이 맞아요! 이제 이 시설을 부지에 배치할 수 있어요. ✅")
            else:
                st.warning(
                    f"한 번 더 확인해 봐요. 넓이는 "
                    f"{'맞아요' if st.session_state.get('verified_area_correct') else '다시 계산해요'}, "
                    + (
                        f"둘레는 {'맞아요' if st.session_state.get('verified_perimeter_correct') else '다시 계산해요'}."
                        if shape in PERIMETER_SHAPES
                        else "이 도형은 넓이만 계산해요."
                    )
                )
                st.caption(
                    f"정답: 넓이 {correct_area:g}m²"
                    + (
                        f" · 둘레 {correct_perimeter:.2f}m"
                        if shape in PERIMETER_SHAPES
                        else ""
                    )
                )

        if st.checkbox("공식 및 분할 힌트 보기", key="draft_show_hint"):
            st.info(
                formula_area
                + ("\n\n" + formula_perimeter if shape in PERIMETER_SHAPES else "")
                + "\n\n"
                + formula_hint
            )

        save_label = "수정 내용 저장" if st.session_state.edit_id else "시설을 부지에 추가"
        if st.button(save_label, disabled=not verified, key="save_facility"):
            if not facility_name.strip():
                st.error("시설 이름을 먼저 적어 주세요.")
            else:
                existing = next(
                    (
                        item
                        for item in st.session_state.facilities
                        if item["id"] == st.session_state.edit_id
                    ),
                    None,
                )
                facility = {
                    "id": existing["id"] if existing else uuid.uuid4().hex[:8],
                    "name": facility_name.strip(),
                    "category": category,
                    "shape": shape,
                    "params": dict(params),
                    "area": correct_area,
                    "perimeter": correct_perimeter if shape in PERIMETER_SHAPES else 0,
                    "x": existing["x"] if existing else 0,
                    "y": existing["y"] if existing else 0,
                    "rotation": existing.get("rotation", 0) if existing else 0,
                }
                if existing:
                    st.session_state.facilities = [
                        facility if item["id"] == existing["id"] else item
                        for item in st.session_state.facilities
                    ]
                    st.success(f"{facility['name']} 시설을 수정했어요.")
                else:
                    st.session_state.facilities.append(facility)
                    st.success(f"{facility['name']} 시설을 추가했어요.")
                st.session_state.edit_id = None
                st.session_state.verification = None
                st.rerun()
    with preview_col:
        st.subheader("격자 미리보기")
        split_lines = st.checkbox("분할선과 계산 힌트 표시", key="draft_split_lines")
        st.plotly_chart(
            make_preview_figure(shape, params, split_lines),
            width="stretch",
            key="draft_preview",
            config={"displayModeBar": False, "scrollZoom": True, "displaylogo": False},
        )
        st.metric("계산된 넓이", f"{correct_area:g} m²")
        if shape in PERIMETER_SHAPES:
            st.metric("계산된 울타리 둘레", f"{correct_perimeter:.2f} m")
        st.caption("둘레는 변의 길이를 모두 더해 계산해요. 삼각형의 옆변은 높이와 꼭짓점 위치로 구해요.")


with tabs[2]:
    st.header("격자 부지에 시설을 배치하고 겹침을 확인해요")
    st.caption("각 칸은 1m × 1m예요. 위치를 옮기거나 90° 회전해 보고, 시설끼리 겹치거나 경계 밖으로 나가지 않게 해요.")
    if not st.session_state.facilities:
        st.info("아직 시설이 없어요. ② 탭에서 도형을 계산하고 첫 시설을 만들어 보세요.")
    else:
        for facility in st.session_state.facilities:
            with st.expander(
                f"{facility['name']} · {CATEGORY_LABELS[facility['category']]} · "
                f"{facility['shape']} · {facility['area']:g}m²"
                + (
                    f" · 울타리 {facility.get('perimeter', 0):.1f}m"
                    if facility["shape"] in PERIMETER_SHAPES
                    else ""
                ),
                expanded=False,
            ):
                position_left, position_mid, position_right = st.columns([2, 2, 2])
                with position_left:
                    facility["x"] = st.slider(
                        f"{facility['name']}의 가로 위치 (m)",
                        0,
                        LAND_SIZE,
                        int(round(facility["x"])),
                        key=f"facility_x_{facility['id']}",
                    )
                with position_mid:
                    facility["y"] = st.slider(
                        f"{facility['name']}의 세로 위치 (m)",
                        0,
                        LAND_SIZE,
                        int(round(facility["y"])),
                        key=f"facility_y_{facility['id']}",
                    )
                with position_right:
                    st.write(f"현재 방향: {facility.get('rotation', 0)}°")
                    st.button(
                        "90° 회전",
                        key=f"rotate_{facility['id']}",
                        on_click=rotate_facility,
                        args=(facility["id"],),
                    )
                    st.button(
                        "도형·크기 수정",
                        key=f"edit_{facility['id']}",
                        on_click=load_facility_for_edit,
                        args=(facility,),
                    )
                    st.button(
                        "삭제",
                        key=f"delete_{facility['id']}",
                        on_click=delete_facility,
                        args=(facility["id"],),
                    )

        geometries, out_of_bounds, collisions = facility_checks(st.session_state.facilities)
        if out_of_bounds:
            st.error("부지 경계 밖으로 나간 시설: " + ", ".join(out_of_bounds) + " · 위치를 안쪽으로 옮기거나 크기를 줄여 주세요.")
        if collisions:
            for first_name, second_name in collisions:
                st.warning(f"⚠️ {first_name} 시설과 {second_name} 시설의 도형이 겹쳐요. 위치를 옮겨 주세요.")
        if not out_of_bounds and not collisions:
            st.success("좋아요! 모든 시설이 부지 안에 있고 서로 겹치지 않아요.")
        st.plotly_chart(
            make_land_figure(st.session_state.facilities),
            width="stretch",
            key="placement_land",
            config={"displayModeBar": False, "scrollZoom": True, "displaylogo": False},
        )
        st.caption(
            f"겹치는 부분은 사용 중인 넓이에서 한 번만 계산해요. "
            f"현재 부지 활용률은 {utilization:.1f}%예요."
        )


with tabs[3]:
    st.header("설계 결과를 분석해요")
    facilities = st.session_state.facilities
    if not facilities:
        st.info("시설을 하나 이상 배치하면 설계 명세서와 효율 분석이 여기에 나타나요.")
    else:
        include_perimeters = any(item["shape"] in PERIMETER_SHAPES for item in facilities)
        report_rows = []
        for item in facilities:
            row = {
                "시설 이름": item["name"],
                "시설 종류": CATEGORY_LABELS[item["category"]],
                "다각형": item["shape"],
                "넓이 (m²)": item["area"],
                "위치 (x, y)": f"({item['x']}, {item['y']})",
                "회전": f"{item.get('rotation', 0)}°",
            }
            if include_perimeters and item["shape"] in PERIMETER_SHAPES:
                row["울타리 둘레 (m)"] = item.get("perimeter", 0)
            report_rows.append(row)
        report_df = pd.DataFrame(report_rows)
        st.subheader(f"📋 {st.session_state.park_name} 설계 명세서")
        report_format = {"넓이 (m²)": "{:.1f}"}
        if include_perimeters:
            report_format["울타리 둘레 (m)"] = "{:.1f}"
        st.dataframe(
            report_df.style.format(report_format),
            width="stretch",
            hide_index=True,
        )

        category_area = {category: 0.0 for category in CATEGORIES}
        for item in facilities:
            category_area[item["category"]] += item["area"]
        category_df = pd.DataFrame(
            [
                {
                    "시설 종류": CATEGORY_LABELS[category],
                    "시설 넓이 (m²)": area,
                    "전체 부지 대비 (%)": area / LAND_AREA * 100,
                }
                for category, area in category_area.items()
            ]
        ).set_index("시설 종류")
        report_left, report_right = st.columns([1, 1])
        with report_left:
            st.subheader("시설 종류별 넓이")
            st.bar_chart(
                category_df[["시설 넓이 (m²)"]],
                color="#4D96FF",
                width="stretch",
            )
            st.dataframe(category_df.style.format(precision=1), width="stretch")
        with report_right:
            st.subheader("🧠 효율 진단")
            if utilization < mission["utilization"][0]:
                st.warning(
                    f"공간이 조금 비어 있어요. {mission['utilization'][0] - utilization:.1f}%p "
                    "더 활용할 수 있어요."
                )
            elif utilization > mission["utilization"][1]:
                st.warning(
                    f"공간이 너무 빽빽해요. 활용률을 "
                    f"{utilization - mission['utilization'][1]:.1f}%p 낮춰 보세요."
                )
            else:
                st.success(f"활용률 {utilization:.1f}%로 미션 범위에 들어왔어요!")
            st.write(
                f"시설이 차지하는 공간은 **{occupied_area:.1f}m²**, "
                f"남은 공간은 **{remaining_area:.1f}m²**예요."
            )
            st.write(
                f"총 울타리 길이는 **{fence_length:.1f}m**예요. "
                f"시설 {len(facilities)}개의 평균 둘레는 "
                f"**{fence_length / len(facilities):.1f}m**예요."
            )
            if collisions or out_of_bounds:
                st.error("겹침이나 경계 이탈을 고치면 공간 분석이 더 정확해져요.")
            elif fence_length <= mission["perimeter"]:
                st.success(f"울타리 제한 {mission['perimeter']}m를 지켰어요. 울타리를 효율적으로 사용 중이에요!")
            else:
                st.info(f"울타리를 {fence_length - mission['perimeter']:.1f}m 줄일 수 있는지 도형을 비교해 보세요.")
            if len(distinct_shapes) < mission["shape_count"]:
                st.info(
                    f"현재 {len(distinct_shapes)}종류를 사용하고 있어요. "
                    f"미션은 {mission['shape_count']}종류 이상을 요구해요."
                )

        st.subheader("✍️ 나의 설계 의도와 수학 전략")
        strategy = st.text_area(
            "어떤 시설을 중요하게 생각했나요? 넓이와 울타리를 어떻게 비교했나요?",
            key="strategy",
            placeholder="예: 넓이가 같은 도형 중 울타리가 짧은 모양을 골라 울타리를 아꼈어요.",
        )
        completed_checks = []
        if min_util <= utilization <= max_util:
            completed_checks.append("활용률")
        if not missing_categories:
            completed_checks.append("필수 시설 종류")
        if len(distinct_shapes) >= mission["shape_count"]:
            completed_checks.append("도형 종류")
        if fence_length <= mission["perimeter"]:
            completed_checks.append("울타리 제한")
        if mission["remaining"] is None or mission["remaining"][0] <= remaining_area <= mission["remaining"][1]:
            completed_checks.append("남은 부지 조건")
        if not collisions and not out_of_bounds:
            completed_checks.append("겹침·경계")
