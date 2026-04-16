from pydantic import BaseModel
from typing import List, Optional

class MatchEvent(BaseModel):
    minute: int
    type: str

    player: Optional[str] = None
    assist: Optional[str] = None
    player_in: Optional[str] = None
    player_out: Optional[str] = None


class MatchContext(BaseModel):
    club_names: Optional[List[str]] = None


class ChatRequest(BaseModel):
    match_id: int
    current_minute: int
    events: List[MatchEvent]
    context: Optional[MatchContext] = None
    total_chat: int = 20


class ChatItem(BaseModel):
    username: str
    message: str
    persona: str


class ChatResponse(BaseModel):
    chats: List[ChatItem]