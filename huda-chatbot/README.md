# 🌸 Huda's Personal RAG Chatbot

A chatbot built with **RAG (Retrieval-Augmented Generation)** architecture that answers questions about Huda Masood using her personal reference document.

## ✨ Features

- **RAG Architecture**: Uses vector embeddings and semantic search
- **OpenAI GPT Integration**: Generates natural, conversational responses
- **Smart Relevance Detection**: Identifies when questions are outside the knowledge base
- **Cute Pinkish UI**: Beautiful, responsive React frontend
- **FastAPI Backend**: Fast, modern Python API
- **Vector Database**: ChromaDB for efficient document retrieval

## 🏗️ Project Structure

```
huda-chatbot/
├── backend/
│   ├── main.py              # FastAPI application with RAG logic
│   ├── requirements.txt     # Python dependencies
│   ├── .env.example         # Environment variables template
│   └── chroma_db/          # Vector database (created on first run)
├── frontend/
│   ├── src/
│   │   ├── App.js          # Main React component
│   │   ├── App.css         
│   │   ├── index.js        # React entry point
│   │   ├── index.css       
│   │   └── components/
│   │       └── ChatMessage.js
│   ├── public/
│   │   └── index.html
│   └── package.json
└── Personal_Reference_Document_For_Huda_Masood_Chatbot.docx
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher
- OpenAI API Key ([Get one here](https://platform.openai.com/api-keys))

### Backend Setup

1. **Navigate to backend directory**
```bash
cd backend
```

2. **Create and activate virtual environment** (recommended)
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-your-actual-api-key-here
```

Or set it directly in your terminal:
```bash
# Windows
set OPENAI_API_KEY=sk-your-actual-api-key-here

# Mac/Linux
export OPENAI_API_KEY=sk-your-actual-api-key-here
```

5. **Copy your document**

Make sure `Personal_Reference_Document_For_Huda_Masood_Chatbot.docx` is in the project root (one level up from backend folder).

6. **Run the backend**
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Open a new terminal and navigate to frontend directory**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Start the development server**
```bash
npm start
```

The app will open at `http://localhost:3000`

## 🎯 How It Works

### RAG Architecture

1. **Document Processing**:
   - The Word document is loaded on backend startup
   - Text is split into manageable chunks (500 characters each)
   - Each chunk is converted to vector embeddings using Sentence Transformers

2. **Vector Database**:
   - ChromaDB stores all document embeddings
   - Enables fast semantic search

3. **Query Processing**:
   - User question is converted to an embedding
   - System finds the 3 most relevant document chunks
   - Relevance score is calculated

4. **Response Generation**:
   - If relevant context is found, it's sent to OpenAI GPT
   - GPT generates a natural response based on the context
   - If no relevant context, a friendly message is returned

## 🎨 UI Features

- **Gradient pink background** with smooth animations
- **Typing indicators** when bot is thinking
- **Smooth scrolling** message feed
- **Responsive design** works on mobile and desktop
- **Pulsing online status** indicator
- **Cute avatar** and modern chat bubbles

## 🔧 Customization

### Change the Theme Colors

Edit `frontend/src/App.css`:
```css
/* Main background gradient */
background: linear-gradient(135deg, #ffeef8 0%, #ffe0f0 50%, #ffd4eb 100%);

/* Header gradient */
background: linear-gradient(135deg, #ff85c0 0%, #ff6baa 100%);

/* Border colors */
border: 3px solid #ffb3d9;
```

### Adjust Relevance Threshold

Edit `backend/main.py`:
```python
# Lower number = stricter relevance (0.5-0.8 recommended)
is_relevant = min(distances) < 0.7
```

### Change Chunk Size

Edit `backend/main.py`:
```python
# Larger chunks = more context per retrieval
chunks = split_into_chunks(text, chunk_size=500)
```

## 📝 API Endpoints

### `POST /chat`
Send a question and get a response.

**Request:**
```json
{
  "question": "What is Huda studying?"
}
```

**Response:**
```json
{
  "answer": "Huda is currently a 7th-semester Bachelor of Science in Software Engineering student at UMT, Lahore!",
  "relevant": true
}
```

### `GET /health`
Check if the API is running.

### `GET /`
Get API status message.

## 🐛 Troubleshooting

### Backend won't start
- Make sure Python dependencies are installed: `pip install -r requirements.txt`
- Check if document path is correct in `main.py`
- Verify OpenAI API key is set

### Frontend can't connect to backend
- Ensure backend is running on port 8000
- Check CORS settings in `main.py`
- Verify the API URL in `frontend/src/App.js` is correct

### "Irrelevant question" responses
- The relevance threshold might be too strict
- Try lowering the threshold in `retrieve_relevant_context()`
- Check if the document loaded correctly on backend startup

### Embeddings taking too long
- First run initializes the vector database (can take 30-60 seconds)
- Subsequent runs are much faster
- Consider using a smaller chunk size if needed

## 🚀 Deployment Tips

### Backend
- Use environment variables for sensitive data
- Consider using Gunicorn for production: `gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker`
- Deploy on platforms like Railway, Render, or AWS

### Frontend
- Build for production: `npm run build`
- Deploy the `build` folder to Netlify, Vercel, or GitHub Pages
- Update API URL to your deployed backend

## 📚 Technologies Used

- **Backend**: FastAPI, OpenAI GPT-3.5, Sentence Transformers, ChromaDB
- **Frontend**: React, CSS3
- **Vector Database**: ChromaDB with DuckDB
- **Embeddings**: all-MiniLM-L6-v2 model

## 👩‍💻 Author

Created  by **Huda Masood** - Software Engineering Student at UMT, Lahore
