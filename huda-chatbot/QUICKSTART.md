# 🚀 Quick Start Guide

## Step-by-Step Setup (5 minutes)

### 1️⃣ Get Your OpenAI API Key
1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Copy it (it looks like: sk-...)

### 2️⃣ Start the Backend

Open Terminal/Command Prompt:

```bash
# Navigate to backend folder
cd backend

# Install Python packages (first time only)

pip install -r requirements.txt

# Set your OpenAI API key
# On Windows:
set OPENAI_API_KEY=sk-your-key-here

# On Mac/Linux:
export OPENAI_API_KEY=sk-your-key-here

# Start the server
uvicorn main:app --reload
```

✅ You should see: "Vector database initialized successfully!"

### 3️⃣ Start the Frontend

Open a NEW Terminal/Command Prompt:

```bash
# Navigate to frontend folder
cd frontend

# Install packages (first time only)
npm install

# Start the app
npm start
```

✅ Browser will open automatically at http://localhost:3000

### 4️⃣ Chat!

Try asking:
- "What is Huda studying?"
- "Tell me about Huda's projects"
- "What are Huda's hobbies?"
- "What is Huda's FYP about?"

## 🆘 Having Issues?

### "ModuleNotFoundError" or "Package not found"
```bash
# Backend:
pip install -r requirements.txt

# Frontend:
npm install
```

### "Connection refused" or "Can't connect to backend"
- Make sure backend is running (check Terminal 1)
- Backend should be at http://localhost:8000

### "OpenAI API Error"
- Check if your API key is correct
- Make sure you have API credits in your OpenAI account
- Verify the key is set in your environment

### "Document not found"
- Make sure `Personal_Reference_Document_For_Huda_Masood_Chatbot.docx` is in the project root folder

## 📁 Folder Structure

```
huda-chatbot/
├── backend/          👈 Terminal 1: Run backend here
├── frontend/         👈 Terminal 2: Run frontend here
└── Personal_Reference_Document_For_Huda_Masood_Chatbot.docx
```

## 🎯 What to Expect

- **First run**: Takes 30-60 seconds to process the document
- **Subsequent runs**: Instant (uses cached embeddings)
- **Response time**: 2-5 seconds per message

Enjoy your chatbot! 💕
