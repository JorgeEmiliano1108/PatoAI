from pydantic import BaseModel

#Request
class ChatRequest(BaseModel):
    message: str

#Response
class ChatResponse(BaseModel):
    response: str

