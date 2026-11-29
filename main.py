from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
def topic_4():
    return{ "message": "welcome to topic 4!"}

@app.get("/health")
def api_status():
    return { "status": "ok", "message": "api is running"}

@app.get("/books")
def get_books():
    return [
        {"title": "Things Fall Apart", "author": "Chinua Achebe", "year": 1958},
        {"title": "There Was A Country", "author": "Chinua Achebe", "year": 2012},
        {"title": "Half of a Yellow Sun", "author": "Chimamanda Ngozi Adichie", "year": 2006}
    ]

@app.get("/books/{book_title}")
def get_book_title(book_title: str):
    books_list = {
        "things fall apart": {
            "title": "things fall apart",
            "author": "chinua achebe",
            "year": 1958
        },

        "there was a country": {
            "title": "there was a country",
            "author": "chinua achebe",
            "year": 2012
        },

        "half of a yellow sun": {
            "title": "half of a yellow sun",
            "author": "chimamanda adichie",
            "year": 2006
        }
    }
    
    book = books_list.get(book_title.lower())
    if book:
        return book
    
    raise HTTPException(status_code=404, detail="Book not found")
