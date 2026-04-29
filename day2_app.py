import streamlit as st
import pandas as pd
import altair as alt

df = pd.DataFrame({
    "월": ["1월", "2월", "3월", "4월"],
    "방문자": [100, 200, 150, 300],
    "매출": [10, 20, 15, 30],
    "만족도": [80, 85, 83, 90]
})

with st.sidebar:
    user_name = st.text_input("이름 : ")
    month = st.selectbox("월", df["월"])

st.title(f"{user_name}님 환영합니다.")
st.header("Text Elements")
st.subheader("Subheader")
st.markdown("""markdown""")

s_row = df[df["월"] == month].iloc[0]
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("방문자", s_row['방문자'])
with col2:
    st.metric("매출", s_row['매출'])
with col3:
    st.metric("만족도", s_row['만족도'])
    
st.header("Data Elements")
col4, col5 = st.columns([3, 1])
with col4:
    st.dataframe(df)
with col5:
    selected_data = {"선택월": month}
    st.json(selected_data)
edited_df = st.data_editor(df, hide_index=True)

st.header("Chart Elements")
col6, col7, col8 = st.columns(3)

with col6:
    chart = alt.Chart(edited_df).mark_line().encode(
    x=alt.X("월", title=None),
    y=alt.Y("방문자", title=None),
    )
    st.altair_chart(chart, use_container_width=True)
with col7:
    chart = alt.Chart(edited_df).mark_bar().encode(
    x=alt.X("월", title=None),
    y=alt.Y("매출", title=None),
    )
    st.altair_chart(chart, use_container_width=True)
with col8:
    chart = alt.Chart(edited_df).mark_area().encode(
    x=alt.X("월", title=None),
    y=alt.Y("만족도", title=None),
    )
    st.altair_chart(chart, use_container_width=True)

e_row = edited_df[edited_df["월"] == month]
st.dataframe(e_row)

st.header("Media Elements")
col9, col10, col11 = st.columns(3)

with col9:
    image = st.file_uploader(
    "이미지",
    type=["PNG", "JPG", "JPEG"]
    )
    if image:
        st.image(image)
with col10:
    audio = st.file_uploader(
    "오디오",
    type=["MP3"]
    )
    if audio:
        st.audio(audio)
with col11:
    video = st.file_uploader(
    "영상",
    type=["MP4", "MPEG4"]
    )
    if video:
        st.video(video)