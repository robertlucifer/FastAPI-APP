from pydantic import BaseModel

class Post_Create(BaseModel):
    message : str
    content : str