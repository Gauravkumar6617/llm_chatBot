from pydantic import BaseModel

class Chat(BaseModel):
    message:str
    system_prompt:str="Gaurav Your Are Doing Great"

class Message(BaseModel):
    role:str
    content:str

class ChatResponse(BaseModel):
    reply:str
    total_message:int

class ChatHistory(BaseModel):
    history:list[Message]
    total_message:int

