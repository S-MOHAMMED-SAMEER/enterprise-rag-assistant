from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os


from database import engine, Base, SessionLocal
from models import User

from auth import (
    hash_password,
    verify_password,
    create_access_token
)

from pdf_reader import read_pdf
from chunker import chunk_text

from embeddings import create_embeddings

from vector_store import (
    store_embeddings,
    search_embeddings,
    clear_collection
)

from chatbot import ask_llm

# ==================================================
# FASTAPI APP
# ==================================================

app = FastAPI()

# ==================================================
# CORS
# ==================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==================================================
# DATABASE
# ==================================================

Base.metadata.create_all(bind=engine)

# ==================================================
# UPLOAD FOLDER
# ==================================================

UPLOAD_DIR = "./uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)

# ==================================================
# HOME
# ==================================================

@app.get("/")
def home():

    return {
        "message": "Backend Running Successfully"
    }

# ==================================================
# SIGNUP
# ==================================================

@app.post("/signup")
def signup(
    username: str,
    email: str,
    password: str
):

    db = SessionLocal()

    try:

        existing_user = db.query(User).filter(
            User.email == email
        ).first()

        if existing_user:

            return {
                "message": "Email already registered",
                "success": False
            }

        hashed_password = hash_password(password)

        new_user = User(
            username=username,
            email=email,
            password=hashed_password
        )

        db.add(new_user)

        db.commit()

        return {
            "message": "User created successfully",
            "success": True
        }

    except Exception as e:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:

        db.close()

# ==================================================
# LOGIN
# ==================================================

@app.post("/login")
def login(
    email: str,
    password: str
):

    db = SessionLocal()

    try:

        user = db.query(User).filter(
            User.email == email
        ).first()

        if not user:

            return {
                "message": "User not found",
                "success": False
            }

        if not verify_password(
            password,
            user.password
        ):

            return {
                "message": "Incorrect password",
                "success": False
            }

        access_token = create_access_token(
            data={
                "sub": user.email
            }
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "success": True
        }

    finally:

        db.close()

# ==================================================
# UPLOAD PDF
# ==================================================

# ==================================================
# UPLOAD PDF
# ==================================================

@app.post("/upload-pdf")
def upload_pdf(
    file: UploadFile = File(...)
):

    try:

        # CLEAR OLD PDF DATA
        clear_collection()

        # SAVE FILE

        file_path = os.path.join(
            UPLOAD_DIR,
            file.filename
        )

        with open(
            file_path,
            "wb"
        ) as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        # READ PDF

        extracted_text = read_pdf(
            file_path
        )

        if not extracted_text:

            raise HTTPException(
                status_code=400,
                detail="No text extracted from PDF"
            )

        # CHUNK TEXT

        chunks = chunk_text(
            extracted_text
        )

        if len(chunks) == 0:

            raise HTTPException(
                status_code=400,
                detail="No chunks created"
            )

        # CREATE EMBEDDINGS

        embeddings = create_embeddings(
            chunks
        )

        # STORE NEW PDF

        store_embeddings(
            chunks,
            embeddings
        )

        return {
            "filename": file.filename,
            "total_chunks": len(chunks),
            "message": "PDF processed successfully",
            "success": True
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
# ==================================================
# ASK QUESTION
# ==================================================

@app.post("/ask")
def ask_question(
    question: str
):

    try:

        # SEARCH DATABASE

        results = search_embeddings(
            question
        )

        # GET CONTEXT

        context_chunks = results["documents"][0]

        if not context_chunks:

            return {
                "question": question,
                "answer": "Answer not found in document.",
                "context_used": []
            }

        # COMBINE CONTEXT

        context = "\n\n".join(
            context_chunks
        )

        # ASK LLM

        answer = ask_llm(
            context=context,
            question=question
        )

        return {
            "question": question,
            "answer": answer,
            "context_used": context_chunks
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )