from jose import jwt
from datetime import datetime, timedelta


SECRET_KEY = "secretkey123"
ALGORITHM = "HS256"


def create_token(username):

    expiry = datetime.utcnow() + timedelta(hours=1)

    token = jwt.encode(
        {
            "username": username,
            "exp": expiry
        },
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token