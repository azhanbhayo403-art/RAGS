from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding
from llama_index.llms.google_genai import GoogleGenAI
import uvicorn
import os
from dotenv import load_dotenv


load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


embed_model = GoogleGenAIEmbedding(model="gemini-2.0-flash", api_key=GEMINI_API_KEY)

Settings.embed_model = embed_model


llm_model = GoogleGenAI(model="gemini-2.0-flash", api_key=GEMINI_API_KEY)
Settings.llm = llm_model


print("Loading documents...")
documents = SimpleDirectoryReader("data").load_data()


index = VectorStoreIndex.from_documents(documents)


query_engine = index.as_query_engine()

print("LlamaIndex with Gemini Embedding and LLM is ready!")

# --- Define API route ---
@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    prompt = data.get("prompt")

    if not prompt:
        return {"error": "No prompt provided."}

    try:
      
        result = query_engine.query(prompt)
        response_text = result.response 
    except Exception as e:
        return {"error": str(e)}

    return {"response": response_text}

def test_query():
    print("Enter your query:")
    prompt = input()
    if prompt:
        try:
            result = query_engine.query(prompt)
            response_text = result.response
            print(f"Response: {response_text}")
        except Exception as e:
            print(f"Error: {str(e)}")
    else:
        print("No prompt provided.")

# --- Start server ---
if __name__ == "__main__":
    # Test the query directly in the terminal before starting the server
    test_query()

    # Start the FastAPI server
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
