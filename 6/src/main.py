import re
from fastapi import FastAPI, Header, HTTPException

app = FastAPI()

REGEX_API_KEY = r"^[A-Za-z0-9]{32}$"

# BEGIN (write your solution here)
@app.get('/validate-api-key')
def apikey(api_key: str = Header(..., alias='X-API-Key')):
    if not re.match(REGEX_API_KEY, api_key):
        raise HTTPException(status_code=400, detail='Invalid API Key format')
    else:
        return {"message": "Access granted"}


# END
