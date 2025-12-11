import streamlit as st

# CSS로 selectbox 크기 조정
st.markdown(
    """
    <style>
    div[data-baseweb="select"] > div {
        font-size: 20px;   /* 글자 크기 */
        height: 50px;      /* 높이 */
    }
    </style>
    """,
    unsafe_allow_html=True
)

# 가격표 딕셔너리
prices = {
    "색소레이저": {
        "레블(얼,목)": 10,
        "피코(얼,목)": 15,
        "산드로A": 12,
        "MLA": 30
    },
    "탄력": {
        "산드로G(얼,목)": 10,
        "오푸스40kJ": 25,
        "티타늄40kJ": 63,
        "포텐자": 20
    },
    "관리": {
        "기본관리": 0,
        "A": 7,
        "B": 13,
        "C": 20
    },
    "도포": {
        "기본앰플": 2,
        "A": 5,
        "B": 10,
        "C": 15
    }
}

st.title("가격표 계산기")

# 가로 배치 (columns)
cols = st.columns(len(prices))

total = 0

# 각 항목을 드롭다운으로 표시
for idx, (category, options) in enumerate(prices.items()):
    with cols[idx]:
        option = st.selectbox(
            f"{category}", 
            list(options.keys()), 
            index=None,  # 처음엔 아무것도 선택되지 않음
            placeholder="▼ 선택하세요"
        )
        if option:
            total += options[option]

# 최종 합계 크게 표시
st.markdown(
    f"<h2 style='text-align:center; font-size:40px; color:#d32f2f;'>총 합계: {total} 만원</h2>", 
    unsafe_allow_html=True
)