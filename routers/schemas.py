from pydantic import BaseModel
from datetime import datetime
class PostBase(BaseModel):
  image_url: str
  title: str
  content: str
  creator: str
class postDisplay(BaseModel):
   id: int
   image_url: str
   title: str
   content: str
   creator: str
   timestamp: datetime
   class config():
    orm_mode = True