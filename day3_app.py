import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(layout="centered")

payment_status = ["수금", "미수금"]
payment_method = {
    "신용카드": "국민/신한/우리",
    "현금": "현금영수증",
    "체크카드": "농협/신협",
    "무통장입금": ""
}

chart_data = pd.DataFrame({
"Month": ["1월", "2월", "3월", "4월", "5월", "6월", "7월", "8월", "9월", "10월", "11월", "12월"],
"Sales": [4300, 4500, 2800, 3600, 3750, 2700, 1800, 2650, 1850, 1300, 4900, 2050]
})
table_data = pd.DataFrame({
"거래내역": ["INV001", "INV002", "INV003", "INV004", "INV005"],
"결제": ["수금", "미수금", "수금", "미수금", "수금"],
"총액": [500, 200, 150, 350, 400],
"지불방법": ["신용카드", "현금", "체크카드", "신용카드", "무통장입금"]
})

# 운영현황
with st.container(border=True):
    st.header("운영 현황")
    st.write("") 
    inner_col1, inner_col2, inner_col3 = st.columns(3)
    
    with inner_col1:
        with st.container(border=True):
            st.markdown("<p style='font-size: 14px; color: gray; margin-bottom: 30px;'>매출 합계</p>", unsafe_allow_html=True)
            st.metric("", "45,231", "20.1%")

    with inner_col2:
        with st.container(border=True):
            st.markdown("<p style='font-size: 14px; color: gray; margin-bottom: 30px;'>회원 가입</p>", unsafe_allow_html=True)
            st.metric("", "+235", "-1.21%")

    with inner_col3:
        with st.container(border=True):
            st.markdown("<p style='font-size: 14px; color: gray; margin-bottom: 30px;'>판매 수익</p>", unsafe_allow_html=True)
            st.metric("", "+12,234", "19%")
            
# 매출현황
st.subheader("매출 현황")
tab1, tab2, tab3 = st.tabs(["📊Bar Chart", "📈Line Chart", "📉Area Chart"])
with tab1:
    chart_bar = alt.Chart(chart_data).mark_bar().encode(
    x=alt.X("Month", sort=None),
    y=alt.Y("Sales")
    )
    st.altair_chart(chart_bar, use_container_width=True)
with tab2:
    chart_line = alt.Chart(chart_data).mark_line(point=True).encode(
    x=alt.X("Month", sort=None),
    y=alt.Y("Sales")
    )
    st.altair_chart(chart_line, use_container_width=True)
with tab3:
    chart_area = alt.Chart(chart_data).mark_area().encode(
    x=alt.X("Month", sort=None),
    y=alt.Y("Sales"),
    )
    st.altair_chart(chart_area, use_container_width=True)
    
# 거래내역
with st.container(border=True):
    st.subheader("📋거래내역 (Read Only)")
    st.write("") 
    st.dataframe(table_data)

with st.container(border=True):
    st.subheader("📝거래내역 (Editable)")
    st.write("") 
    edited_table_data = st.data_editor(table_data, 
                                       hide_index=True, 
                                       column_config=
                                       {
                                           "거래내역": st.column_config.Column(disabled=True),
                                            "결제": st.column_config.SelectboxColumn(
                                                options=payment_status,
                                                required=True),                                     
                                            "총액": st.column_config.NumberColumn(
                                                help="0에서 1000 사이의 금액만 입력 가능합니다.",
                                                min_value=0,
                                                max_value=1000),
                                            "지불방법": st.column_config.SelectboxColumn(
                                                "지불 방법",
                                                options=payment_method.keys(),
                                                required=True)
                                        }
                                    )   

# # 총계
# summary_df = pd.DataFrame([{
#     "거래내역": "📋 전체 합계", 
#     "총액": f"{edited_table_data['총액'].sum():,.0f} 원"
# }])

# st.dataframe(summary_df, hide_index=True, use_container_width=True)

# 지불방법 선택 & 찬반 투표
@st.dialog("의견 제출")
def vote_dialog(vote_type):
    st.write(f"{vote_type}하는 이유는 무엇입니까?")
    reason = st.text_input("그 이유는...", placeholder="")
    if st.button("제출"):
        if reason.strip():
            st.session_state.vote_result = {
                "type": vote_type,
                "reason": reason
            }
            st.rerun()
        else:
            st.error("이유를 입력해야 제출이 가능합니다.")
    
method_col1, vote_col2 = st.columns(2)
with method_col1:
    with st.container(border=True):
        st.subheader("지불 방법 선택")
        st.caption("지불 방법을 선택하세요")
        choice = st.radio("방법", options = payment_method.keys(), captions=payment_method.values(), label_visibility="collapsed")
        choice_value = payment_method[choice]
        if choice == "신용카드":
            st.success(f"{choice_value} 수수료 면제")
        elif choice == "현금":
            st.info(choice_value)
        elif choice == "체크카드":
            st.warning(f"{choice_value} 5% 할인")

    with vote_col2:
                with st.container(border=True):
                    st.subheader("찬/반 투표")
                    if "vote_result" not in st.session_state:
                        st.caption("찬/반 투표에 참여해주세요.")
                        vote_inner_col1, vote_inner_col2 = st.columns(2)
                        with vote_inner_col1:
                            if st.button("찬성", use_container_width=True):
                                vote_dialog("찬성")
                        with vote_inner_col2:
                            if st.button("반대", use_container_width=True):
                                vote_dialog("반대")
                    else:
                        result = st.session_state.vote_result
                        st.success(f"{result['type']}하시는 이유는 '{result['reason']}'입니다.")
                        
                        if st.button("다시 투표하기"):
                            del st.session_state.vote_result
                            st.rerun()

# 서두르세요(CTA)
with st.container(border=True):
    label_col1, label_col2 = st.columns([1, 20])
    with label_col1:
        st.write("⚠️")
    with label_col2:
        st.markdown("**서두르세요!**")
        st.write("주말 채널 주도권을 룸메에게 뺏겨서야 되겠습니까?")

# VIDEO
videos = {
    "멜로": {
        "url": "https://www.youtube.com/watch?v=0pdqf4P9MB8",
        "desc": "주말엔 무조건 멜로 정주행이지"
    },
    "미스터리": {
        "url": "https://www.youtube.com/watch?v=YoHD9XEInc0",
        "desc": "한번 미스터리에 빠지면 못 헤어나와요"
    },
    "스릴러": {
        "url": "https://www.youtube.com/watch?v=6hB3S9bIaco",
        "desc": "어제 다 못 본 그장면에서 다시 봐야지"
    },
    "액션": {
        "url": "https://www.youtube.com/watch?v=TcMBFSGVi1c",
        "desc": "스트레스를 시원하게 날려버려요!"
    }
}

if "choice_video" not in st.session_state:
    st.session_state.choice_video = "멜로"

cols = st.columns(len(videos))

for i, genkey in enumerate(videos.keys()):
    with cols[i]:
        if st.button(genkey, use_container_width=True):
            st.session_state.choice_video = genkey
            
st.write()
if st.session_state.choice_video:
    st.write(f"현재 선택된 장르:{st.session_state.choice_video}")
    choice_data = videos[st.session_state.choice_video]
    st.video(choice_data["url"])

#익스팬더
for genkey, info in videos.items():
    label = f"{genkey} (▶️재생중)" if genkey == st.session_state.choice_video else genkey
    with st.expander(label):
        st.write(info["desc"])
