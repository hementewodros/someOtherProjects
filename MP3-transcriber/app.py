import whisper
import textwrap

def format_timestamp(seconds: float) -> str:
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    milliseconds = int((seconds - int(seconds)) * 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{milliseconds:03}"

def split_text(text, max_words=2, max_chars=15):
    words = text.strip().split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = []
        char_count = 0
        word_count = 0
        while i < len(words) and word_count < max_words:
            word = words[i]
            if char_count + len(word) + (1 if chunk else 0) > max_chars:
                break
            chunk.append(word)
            char_count += len(word) + (1 if chunk else 0)
            i += 1
            word_count += 1
        chunks.append(" ".join(chunk))
    return chunks

# Load Whisper model
model = whisper.load_model("base")

# Transcribe audio
result = model.transcribe("C:/Users/ShadyZ/Documents/personal-projects/MP3-TRANSCRIBER/your_audio.mp3")

# Write to .srt file with formatting
with open("transcription.srt", "w", encoding="utf-8") as srt_file:
    counter = 1
    for segment in result["segments"]:
        segment_start = segment["start"]
        segment_end = segment["end"]
        text = segment["text"]

        # Split text into smaller chunks
        chunks = split_text(text, max_words=2, max_chars=15)

        # Calculate duration per chunk
        total_time = segment_end - segment_start
        chunk_duration = total_time / len(chunks)

        for i, chunk in enumerate(chunks):
            start = format_timestamp(segment_start + i * chunk_duration)
            end = format_timestamp(segment_start + (i + 1) * chunk_duration)

            srt_file.write(f"{counter}\n")
            srt_file.write(f"{start} --> {end}\n")
            srt_file.write(f"{chunk}\n\n")
            counter += 1

print("✅ SRT file created: transcription.srt")
