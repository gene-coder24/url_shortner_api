from fastapi import FastAPI,HTTPException
from fastapi.responses import RedirectResponse
import secrets
import string
from database import get_connection,create_table,DB_NAME

from models import URLRequest, URLResponse
import sqlite3
app = FastAPI()

create_table()

def generate_short_code():
    characters = string.ascii_letters+ string.digits
    return ''.join(secrets.choice(characters) for _ in range(6))

@app.post('/shorten', response_model = URLResponse)
def shorten_url(request: URLRequest):
    short_code= generate_short_code()
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO urls (short_code, original_url) VALUES (?, ?)",(short_code,request.original_url))
    conn.commit()
    conn.close()
    return URLResponse(
        short_code = short_code,
        short_url = f"short.ly/{short_code}"
    )
        

@app.get("/{short_code}")
def redirect_url(short_code:str):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT original_url FROM urls WHERE short_code = ?",(short_code,))
    result = cursor.fetchone()
    conn.close()

    if result is None:
        raise HTTPException(status_code=404, detail="Short URL not found")

    return RedirectResponse(url=result[0])



