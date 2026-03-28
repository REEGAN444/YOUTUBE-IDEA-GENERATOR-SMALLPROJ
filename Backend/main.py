from fastapi import FastAPI, Query
from google_trends import get_trending_keywords
from youtube_trends import get_youtube_trending_videos
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API Key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("❌ OpenAI API key is missing. Check your .env file")

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

# Initialize FastAPI app
app = FastAPI(
    title="AI YouTube Idea Generator API",
    description="Generates trending YouTube video ideas using AI",
    version="1.0"
)

@app.get("/generate_ideas/")
def generate_video_ideas(
    topic: str = Query(..., title="Topic"),
    audience: str = Query("Beginners", title="Target Audience"),
    region: str = Query("US", title="Region")
):
    try:
        # Fetch trending keywords
        trending_keywords = get_trending_keywords(topic)
        if not trending_keywords:
            trending_keywords = ["No trending keywords found"]

    except Exception as e:
        trending_keywords = [f"Error fetching keywords: {str(e)}"]

    try:
        # Fetch trending YouTube videos
        trending_videos = get_youtube_trending_videos(topic, region)
        if not trending_videos:
            trending_videos = [{"title": "No trending videos", "url": "#"}]

    except Exception as e:
        trending_videos = [{"title": f"Error: {str(e)}", "url": "#"}]

    # Build prompt
    prompt = f"""
    Generate 5 engaging YouTube video ideas on "{topic}" for a "{audience}" audience.

    Use these trending keywords:
    {', '.join(trending_keywords)}

    Take inspiration from these trending YouTube videos:
    {', '.join([video['title'] for video in trending_videos])}

    Make the ideas:
    - Catchy
    - SEO friendly
    - Click-worthy
    """

    try:
        # OpenAI API call
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        ideas = response.choices[0].message.content.strip()

    except Exception as e:
        ideas = f"❌ OpenAI API Error: {str(e)}"

    return {
        "topic": topic,
        "audience": audience,
        "region": region,
        "trending_keywords": trending_keywords,
        "trending_videos": trending_videos,
        "ideas": ideas
    }