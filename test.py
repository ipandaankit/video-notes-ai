from youtube_transcript_api import YouTubeTranscriptApi

video_id = "3fumBcKC6RE"

print("Testing...")

transcript = YouTubeTranscriptApi.get_transcript(video_id)

print("SUCCESS")
print(transcript[:2])