from youtube_transcript_api import YouTubeTranscriptApi
from transformers import pipeline

video_id = "3fumBcKC6RE"

print("Fetching transcript...")

try:
    transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=['en'])
    text = " ".join([t['text'] for t in transcript])

    print("Loading model...")

    summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

    print("Generating summary...")

    summary = summarizer(text[:1000], max_length=150, min_length=50)

    print("\n===== AI NOTES =====\n")
    print(summary[0]['summary_text'])

except Exception as e:
    print("ERROR:", e)