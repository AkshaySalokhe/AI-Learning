from pydantic import BaseModel
from pydantic import Field

class UserCreate(BaseModel):

    name: str

    email: str

    password: str = Field(
    min_length=6,
    max_length=50
    )

class UserLogin(BaseModel):

    email: str

    password: str = Field(
    min_length=6,
    max_length=50
    )
    