from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings
import os
from typing import List
import docx2txt
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize models
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

# Initialize Chroma client (new API)
chroma_client = chromadb.Client(Settings(
    persist_directory="./chroma_db",
    anonymized_telemetry=False
))

# Initialize OpenAI client with API key from environment (optional)
api_key = os.getenv("OPENAI_API_KEY")
if api_key:
    print(f"OpenAI API Key loaded: {api_key[:20]}...")
    client = OpenAI(api_key=api_key)
else:
    print("WARNING: OPENAI_API_KEY not found. Operating in retrieval-only mode.")
    client = None

class Query(BaseModel):
    question: str

class ChatResponse(BaseModel):
    answer: str
    relevant: bool

# Initialize vector database
def initialize_vector_db(document_path: str):
    """Process document and create embeddings"""
    try:
        # Extract text from docx
        text = docx2txt.process(document_path)
        
        # Split text into chunks
        chunks = split_into_chunks(text, chunk_size=500)
        
        # Delete existing collection if it exists
        existing_collections = [c.name for c in chroma_client.list_collections()]
        if "huda_knowledge" in existing_collections:
            chroma_client.delete_collection("huda_knowledge")
        
        # Create new collection
        collection = chroma_client.create_collection("huda_knowledge")
        
        # Generate embeddings and add to collection
        for i, chunk in enumerate(chunks):
            embedding = embedding_model.encode(chunk).tolist()
            collection.add(
                embeddings=[embedding],
                documents=[chunk],
                ids=[f"chunk_{i}"]
            )
        
        return True
    except Exception as e:
        print(f"Error initializing vector DB: {e}")
        return False

def split_into_chunks(text: str, chunk_size: int = 500) -> List[str]:
    """Split text into chunks by sentences for better quality"""
    import re
    
    # Clean up text
    text = text.strip()
    
    # Split into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)
    sentences = [s.strip() for s in sentences if s.strip() and len(s.strip()) > 10]
    
    chunks = []
    current_chunk = []
    current_size = 0
    
    for sentence in sentences:
        sentence_length = len(sentence) + 1
        
        # If adding this sentence would exceed chunk size and we have content, save chunk
        if current_size + sentence_length > chunk_size and current_chunk:
            chunks.append(' '.join(current_chunk))
            current_chunk = [sentence]
            current_size = sentence_length
        else:
            current_chunk.append(sentence)
            current_size += sentence_length
    
    # Add remaining chunk
    if current_chunk:
        chunks.append(' '.join(current_chunk))
    
    return chunks

def retrieve_relevant_context(question: str, top_k: int = 3) -> tuple:
    """Retrieve the BEST relevant chunk from vector database"""
    try:
        collection = chroma_client.get_collection("huda_knowledge")
        question_embedding = embedding_model.encode(question).tolist()
        
        results = collection.query(
            query_embeddings=[question_embedding],
            n_results=top_k
        )
        
        if results and results['documents'] and len(results['documents'][0]) > 0:
            # Get only the FIRST (best) result
            best_context = results['documents'][0][0]
            
            # Check relevance based on distance
            distances = results.get('distances', [[1.0]])[0]
            best_distance = distances[0]
            
            # BALANCED threshold - accept good Huda questions, reject others
            # 0.85 allows more valid Huda questions while still filtering garbage
            is_relevant = best_distance < 0.85
            
            print(f"\nQuestion: {question}")
            print(f"Best distance: {best_distance}, Is relevant: {is_relevant}")
            if is_relevant:
                print(f"Retrieved: {best_context[:100]}...")
            
            return best_context, is_relevant
        
        return "", False
    except Exception as e:
        print(f"Error retrieving context: {e}")
        return "", False

def generate_response(question: str, context: str, is_relevant: bool) -> str:
    """Generate response - return meaningful information"""
    if not context or context.strip() == "" or not is_relevant:
        return "I don't have information about that. Please ask me about Huda Masood."
    
    # If OpenAI API is available, use it
    if client is not None:
        try:
            print(f"\n=== Using OpenAI ===")
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Answer based on the given context. Be concise but informative (2-3 sentences)."},
                    {"role": "user", "content": f"Based on this: {context}\n\nQuestion: {question}\n\nProvide a clear answer in 2-3 sentences:"}
                ],
                temperature=0.7,
                max_tokens=150
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"OpenAI error: {e}")
    
    # EXTRACTION: Get first 2-3 sentences for better information
    print("\n=== Using smart extraction ===")
    
    context = context.strip()
    
    # Split into sentences
    import re
    sentences = re.split(r'(?<=[.!?])\s+', context)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if not sentences:
        return context[:200] if len(context) > 200 else context
    
    # Combine first 2-3 sentences (or until ~250 chars)
    answer_parts = []
    total_length = 0
    
    for i, sentence in enumerate(sentences):
        if i < 3 and total_length < 250:  # Up to 3 sentences, max 250 chars
            answer_parts.append(sentence)
            total_length += len(sentence) + 1
        else:
            break
    
    answer = ' '.join(answer_parts)
    
    # Remove "reports, and email content." prefix if present
    if answer.lower().startswith(('reports', 'email')):
        words = answer.split()
        if len(words) > 5:
            answer = ' '.join(words[5:])
    
    return answer if answer else context[:200]

@app.on_event("startup")
async def startup_event():
    """Initialize vector database on startup"""
    document_path = "../Personal_Reference_Document_For_Huda_Masood_Chatbot.docx"
    if os.path.exists(document_path):
        initialize_vector_db(document_path)
        print("Vector database initialized successfully!")
    else:
        print(f"Warning: Document not found at {document_path}")

@app.get("/")
async def root():
    return {"message": "Huda's Chatbot API is running!"}

@app.post("/chat", response_model=ChatResponse)
async def chat(query: Query):
    """Handle chat queries"""
    try:
        # Retrieve relevant context
        context, is_relevant = retrieve_relevant_context(query.question)
        
        # Generate response
        answer = generate_response(query.question, context, is_relevant)
        
        return ChatResponse(answer=answer, relevant=is_relevant)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
