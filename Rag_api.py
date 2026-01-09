from fastapi import FastAPI
from pydantic import BaseModel




import fastapi
from fastapi.middleware.cors import CORSMiddleware
import json
import chromadb
import os
from mistralai import Mistral
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class QueryModel(BaseModel):
    user_query: str

# --- SETUP ---
model_name = "mistral-small-latest"
client = Mistral(api_key=os.getenv('MISTRAL_API_KEY'))

# 1. ADDED: Global History Storage
chat_history = [] 


with open('Vector_data_chunks.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

chunks = data['chunks']
videos = data['videos']
chroma_client = chromadb.PersistentClient(path="./vector_storage_jaskirat")
collection = chroma_client.get_or_create_collection(name="jaskirat_collection_youtube")

def format_time(seconds):
    mins = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{mins}:{secs:02d}"

# 2. UPDATED: Summary function now accepts history
def generate_mistral_summary(query, matched_text, video_data, meta, history):
    full_matched_segment = " ".join(matched_text) if isinstance(matched_text, list) else matched_text
    start_min = format_time(meta[0]['start'])
    end_min = format_time(meta[0]['end'])

    # We provide the AI with the history so it knows what "that" or "it" refers to
    history_str = "\n".join([f"{m['role']}: {m['content']}" for m in history[-3:]])

    prompt = f"""
    You are a video search assistant. 
    
    [CONVERSATION HISTORY]
    {history_str}

    [USER DATA]
    User Query: {query}
    Video Name: {video_data['audio_name']}
    Time: {start_min} to {end_min}

    [MATCHED SEGMENT]
    "{full_matched_segment}"

    [TASK]
    1. If the user is asking a follow-up about the previous topic, use the history and matched segment to explain.
    2. Start with: "Found in video {meta[0]['video_id']} at {start_min}"
    3. Summarize clearly.
    """

    try:
        chat_response = client.chat.complete(
            model=model_name,
            messages=[{"role": "user", "content": prompt}]
        )
        return chat_response.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ Error: {e}"

# --- 3. UPDATED: MAIN INTERACTION LOOP ---
print("Chatbot Ready! (Type 'quit' to stop)")

# while True:
#     user_query = input("\nYou: ")
#     if user_query.lower() in ['quit', 'exit']: break

#     # DECISION LOGIC: 
#     # If the query is very short/contextual, we could skip search, 
#     # but usually, we search anyway to find the most relevant chunk.
#     results = collection.query(query_texts=[user_query], n_results=1)
    
#     best_match_text = results['documents'][0]
#     best_match_meta = results['metadatas'][0]
#     matched_id = best_match_meta[0]['video_id']
    
#     if matched_id in videos:
#         found_video = videos[matched_id]
#         ans = generate_mistral_summary(user_query, best_match_text, found_video, best_match_meta, chat_history)
        
#         # 4. SAVE TO HISTORY
#         chat_history.append({"role": "user", "content": user_query})
#         chat_history.append({"role": "assistant", "content": ans})
        
#         print(f"\nAI: {ans}")
#         print(chat_history,'chat_history')
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True, # Recommended if you plan on using cookies/auth
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/get-message")
def get_message(data: QueryModel):
    user_query = data.user_query
    
    


    # DECISION LOGIC: 
    # If the query is very short/contextual, we could skip search, 
    # but usually, we search anyway to find the most relevant chunk.
    results = collection.query(query_texts=[user_query], n_results=1)
    
    best_match_text = results['documents'][0]
    best_match_meta = results['metadatas'][0]
    matched_id = best_match_meta[0]['video_id']
    
    if matched_id in videos:
        found_video = videos[matched_id]
        ans = generate_mistral_summary(user_query, best_match_text, found_video, best_match_meta, chat_history)
        
        # 4. SAVE TO HISTORY
        chat_history.append({"role": "user", "content": user_query})
        chat_history.append({"role": "assistant", "content": ans})
        
        print(f"\nAI: {ans}")
        print(chat_history,'chat_history')
        return {
        "status": "success",
        "data":ans
    } 
    



# @app.post("/get-data")
# def testing(data: QueryModel):
#     user_query = data.user_query
#     return "hello"+user_query

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
