import streamlit as st
import requests
import random

st.set_page_config(
    page_title="FEED PICK",
    page_icon="🎬"
)

st.title("🎬 FEED PICK")
st.subheader("나만의 유튜브 영상 추천 서비스")

st.write("원하는 취향을 선택해 보세요!")

category = st.selectbox(
    "어떤 영상을 보고 싶나요?",
    ["먹방", "뷰티·패션", "스포츠", "여행·문화", "음악", "정치", "영화"]
)

mood = st.selectbox(
    "어떤 분위기를 원하나요?",
    ["재미있는", "편안한", "유익한", "무서운"]
)

length = st.selectbox(
    "영상 길이를 선택하세요.",
    ["짧은 영상", "긴 영상", "상관없음"]
)

if st.button("내 취향 영상 찾기"):
    st.success("선택 완료!")
    st.write("관심 분야:", category)
    st.write("영상 분위기:", mood)
    st.write("영상 길이:", length)

# 유튜브 영상 검색 함수
def search_youtube(keyword, duration):

    api_key = st.secrets["YOUTUBE_API_KEY"]

    url = "https://www.googleapis.com/youtube/v3/search"

    params = {
        "key": api_key,
        "part": "snippet",
        "q": keyword,
        "type": "video",
        "maxResults": 10,
        "regionCode": "KR",
        "relevanceLanguage": "ko",
        "videoDuration": duration,
        "videoEmbeddable": "true"
    }

    response = requests.get(url, params=params)

    data = response.json()

    return data.get("items", [])

st.write("유튜브 추천 영상")

keyword = category + " " + mood

if length == "짧은 영상":
    duration = "short"
elif length == "긴 영상":
    duration = "long"
else:
    duration = "any"

videos = search_youtube(keyword, duration)

if videos:
    for video in videos:
        video_id = video["id"]["videoId"]
        title = video["snippet"]["title"]

        st.subheader(title)
        st.video("https://www.youtube.com/watch?v=" + video_id)
else:
    st.warning("검색된 영상이 없습니다.")
