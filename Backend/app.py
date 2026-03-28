import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/generate_ideas/"

st.title("🚀 AI Powered YouTube Idea Generator")

topic = st.text_input("Enter Your Topic:", "AI")
audience = st.selectbox("Target Audience:", ["Beginner", "Intermediate", "Experts"])
region = st.text_input("YouTube region (e.g: US, IN, UK):", "US")


if st.button("Generate Video Ideas"):
    params = {"topic": topic, "audience": audience, "region": region}
    response = requests.get(API_URL, params=params)

    if response.status_code == 200:
        data = response.json()

        # ✅ Keywords
        st.subheader("🔥 Trending Keywords")
        if data["trending_keywords"]:
            st.write(", ".join(data["trending_keywords"]))
        else:
            st.write("No trending keywords found.")

        # ✅ Videos
        st.subheader("📺 Trending YouTube Videos")
        if data["trending_videos"]:
            for video in data["trending_videos"]:
                st.markdown(f"[{video['title']}]({video['url']})")
        else:
            st.write("No trending videos found.")

        # ✅ AI Ideas
        st.subheader("💡 AI Generated Ideas")
        st.write(data["ideas"])

    else:
        st.error("Failed to fetch data from API")