from pydantic import BaseModel, Field, EmailStr, ConfigDict

class BookCreate(BaseModel):
    title: str = Field(min_length=5, max_length=50)
    description: str | None = Field(default=None, max_length=100)
    author: str | None = Field(default="Anonim", max_length=100)


class BookResponse(BaseModel):
    title: str = Field(min_length=5, max_length=50)
    description: str | None = Field(default=None, max_length=100)
    author: str | None = Field(default="Anonim", max_length=100)


    model_config = ConfigDict(from_attributes=True)