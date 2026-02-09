# Learn with Jiji – Backend Service

This project is a backend service built for **Learn with Jiji**, an AI-driven learning companion.  
The backend accepts user queries, stores them, fetches relevant learning resources, and returns a structured response consumable by a frontend (mobile/web).

> Note: No real AI integration is used. Responses are mocked as per assignment instructions.

---

## Tech Stack

- **Python**
- **FastAPI** – Backend framework
- **Supabase** – PostgreSQL database, Auth, and Storage
- **Uvicorn** – ASGI server

---

## Features Implemented

- REST API to accept user learning queries
- Stores user queries in database
- Fetches relevant learning resources (PPT / Video)
- Returns structured JSON response
- Supabase Row Level Security (RLS) enabled
- Clean request/response contracts
- Basic input validation

---

## Database Schema (Supabase)

### Tables:
- **profiles** – stores user profile data (mocked)
- **queries** – stores user search queries
- **resources** – stores learning resources (PPT / Video)

Row Level Security (RLS) is enabled on all tables with public SELECT and INSERT policies for demo purposes.

---

## API Endpoint

### `POST /ask-jiji`


### Request Body 
```
{
  "query": "Explain RAG"
}
```

### Response
```
{
  "answer": "Explain RAG is explained using curated learning resources.",
  "resources": [
    {
      "title": "Intro to RAG",
      "type": "ppt",
      "url": "https://example.com/rag.ppt"
    },
    {
      "title": "What is RAG?",
      "type": "video",
      "url": "https://youtube.com"
    }
  ]
}
```
## How to Run Locally

Clone the repository
```
git clone https://github.com/ShuklaShivangi/Learn-With-Jiji.git
cd Learn-With-Jiji
```

Create and activate virtual environment
```
python -m venv venv
venv\Scripts\activate
```

Install dependencies
```
pip install -r requirements.txt
```

Create .env file
```
SUPABASE_URL=https://<project-id>.supabase.co
SUPABASE_KEY=<anon-public-key>
```

Run the server
```
python -m uvicorn main:app --reload
```

Open Swagger UI
http://127.0.0.1:8000/docs

## Security Notes

Supabase Row Level Security (RLS) enabled

Secrets managed using environment variables

No sensitive keys committed to repository

## Possible Improvements:

User-specific authentication & authorization

Pagination and filtering for resources
