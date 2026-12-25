from fastapi import FastAPI

app = FastAPI()

# BEGIN (write your solution here)
@app.get('/square')
def squar(number: int | None = None):
    if number is None:
        return {"number": None, "square": None}
    else:
        return {"number": number, "square": number*number}

# END
