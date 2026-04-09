from pytube import YouTube
from moviepy.editor import AudioFileClip
import os

def download_youtube_audio_as_wav(youtube_url, output_folder="output", filename="audio"):
    # Create output directory if not exists
    os.makedirs(output_folder, exist_ok=True)

    # Download audio stream
    yt = YouTube(youtube_url)
    audio_stream = yt.streams.filter(only_audio=True).first()
    audio_file_path = os.path.join(output_folder, filename + ".mp4")
    print(f"Downloading audio to {audio_file_path}...")
    audio_stream.download(output_path=output_folder, filename=filename + ".mp4")

    # Convert to WAV using moviepy
    print("Converting to WAV...")
    clip = AudioFileClip(audio_file_path)
    wav_path = os.path.join(output_folder, filename + ".wav")
    clip.write_audiofile(wav_path)

    # Cleanup (optional): remove the original downloaded mp4 file
    os.remove(audio_file_path)
    print(f"Saved WAV file at: {wav_path}")

# Example usage
if __name__ == "__main__":
    url = input("Enter YouTube URL: ")
    download_youtube_audio_as_wav(url)
