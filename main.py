import os 
import subprocess
import re 
files = os.listdir("videos")
for file in files:
    tutorial_number = file.split(" [")[0].split(" #")[1]
    print(tutorial_number)
    safe_file = re.sub(r'[\\/*?:"<>|｜\[\]]', "", file)

    input_path = os.path.join("videos", file)
    output_path = os.path.join("audios", safe_file + ".mp3")

    os.makedirs("audios", exist_ok=True)

    subprocess.run([
        "ffmpeg", "-i", input_path, "-vn", "-acodec", "libmp3lame",
        "-ab", "192k", "-ar", "44100", output_path
    ])