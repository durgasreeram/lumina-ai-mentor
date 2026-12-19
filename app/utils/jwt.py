import os
from dotenv import load_dotenv
from jose import jwt, JWTError
from datetime import datetime, timedelta

load_dotenv()

SECRET_KEY = os.getenv("JWT_SECRET_KEY") #signs tokens; whoever knows it can forge tokens, so it lives in .env
ALGORITHM = "HS256"  #beginner alg
ACCESS_TOKEN_EXP_MINUTES = 60 #Token lifetime

if not SECRET_KEY:
    raise RuntimeError("JWT_SECRET_KEY is not set. Add it to your .env file.")


def create_access_token(data: dict):

    to_encode = data.copy() #we dont directly modify the data itself, so took copy of it

    expire = datetime.utcnow() + timedelta(minutes = ACCESS_TOKEN_EXP_MINUTES) #expiry time calculation

    to_encode.update({"exp": expire}) #appends expire time to datacopy(to_encode)

    encoded_jwt = jwt.encode( #encoding of to_encode along with key and alg
        to_encode,
        SECRET_KEY,
        algorithm = ALGORITHM
    )

    return encoded_jwt


#verify tokens
def verify_token(token: str):

    try:
        payload = jwt.decode(       #decoding the token and verifying the token's expiry time, any modifications
            token,
            SECRET_KEY,
            algorithms = [ALGORITHM]
        )

        return payload

    except JWTError:            # if expired or modified -> returns none
        return None
