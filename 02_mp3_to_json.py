import whisper
import json
import os

model = whisper.load_model("large-v2")

audios=os.listdir("rag_all_audios")

for audio in audios:
    if ("_" in audio):
         number = audio.split("_")[0]
         title = audio.split("_")[1][:-4]
         #result = model.transcribe(audio = f"audios/{audio}", 
         result = model.transcribe(audio = f"audios/sample.mp3", 
                              # language="hi",
                              # task="translate",
                              # word_timestamps=False )
         #result=model.transribe(audio ="rag_all_audios/16_Exercise 1 - Solution & Shoutouts.mp3",
                           language="hi",
                           task="translate",
                          word_timestamps=False)

         chunks=[]
         for segment in result["segments"]:
            chunks.append({"number": number, "title":title, "start": segment["start"], "end": segment["end"], "text": segment["text"]})
        
         chunks_with_metadata = {"chunks": chunks, "text": result["text"]}

         with open(f"jsons/{audio}.json", "w") as f:
             json.dump(chunks_with_metadata,f)
            