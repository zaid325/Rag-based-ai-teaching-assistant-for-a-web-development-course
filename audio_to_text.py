import whisper
import os
import json
audio_path = r"C:\Users\PC\DATA SCIENCE\rag based ai teaching assistant projrect\audios\sample.mp3"

model=whisper.load_model("large-v2")

result=model.transcribe(audio_path,
                        language="hi" ,
                        task="translate")
chunk=[]

for segment in result["segments"]:
    chunk.append({"start" : segment["start"] , "end" : segment["end"] , "text" : segment["text"]})

print(chunk)

with open("text.json" , "w" , encoding="utf-8") as f:
    json.dump(chunk , f)