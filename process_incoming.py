import pandas as pd
import numpy as np
import joblib
from sklearn.metrics.pairwise import cosine_similarity 
import requests

def create_embedding(text_list):
    r=requests.post("http://localhost:11434/api/embed" , json={
        "model":"bge-m3",
        "input":text_list
        })
    embedding=r.json()["embeddings"]
    return embedding
def inference(prompt):
    r=requests.post("http://localhost:11434/api/generate" , json={
        "model": "llama3.2:1b",
        "prompt":prompt,
        "stream":False
    })

    response=r.json()
    print(response)
    return response

df=joblib.load("embeddings.joblib")

incoming_query=input("Ask your question: ")
question_embedding=create_embedding([incoming_query])[0]
similatities=cosine_similarity(np.vstack(df["embedding"]) , [question_embedding]).flatten()
print(similatities)

top_results=5
max_indx=similatities.argsort()[::-1][0:top_results]
#print(max_indx)
new_df=df.iloc[max_indx]
#print(new_df[["title" , "number","text"]])

prompt=f'''
i am teaching web development course from this sigma web development course . here are videos chunks containg video number, video title , video start time in seconds 
and video end time in seconds
f{new_df[["title" , "number","text" , "start" , "end"]].to_json(orient="records")}

-----------------------------------------------------------------------------------------
{incoming_query}
user has asked a question related to this course provide him with suitablw answer like which video contains his requriement and at what time stamp he can find it .
if the user asked quedtion is not related to this course simply reply with "i am sorry , i could only answer questions relates to this course
'''
with open("prompt.txt" , "w") as f:
    f.write(prompt)
#for index , item in new_df.iterrows():
#    print(index , item["title"] , item["number"] , item["text"] , item["start"] , item["end"])

response=inference(prompt)["response"]
print(response)
with open("response.txt" , "w") as f:
    f.write(response)

