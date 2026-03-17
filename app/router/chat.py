from fastapi import APIRouter, HTTPException
from app.model.chat import Chat, ChatResponse, ChatHistory, Message
from app.service.llm import chat_with_llm, get_history, clear_history

router = APIRouter(tags=["chats"], prefix="/chats")

@router.post("/", response_model=ChatResponse, summary="Chat with LLM")
async def chat(request: Chat):
    try:
        reply = chat_with_llm(
            message=request.message,
            system_prompt=request.system_prompt
        )
        # Fix: Change total_messages (plural) to total_message (singular)
        return ChatResponse(
            reply=reply,
            total_message=len(get_history()) 
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"LLM ERR: {str(e)}")

@router.get("/history", response_model=ChatHistory, summary="Get chat history")
async def history():
    raw = get_history()
    messages = [Message(role=m["role"], content=m["content"]) for m in raw]
    return ChatHistory(
        history=messages,
        total_message=len(messages) # Fix: match the singular model field
    )

@router.delete("/reset", summary="Reset chat history")
async def reset():
    clear_history()
    return {"message": "Chat history cleared. Starting fresh!"}