# backend/memory/session_store.py
from typing import Dict, Any, List
import uuid

class SessionStore:
    def __init__(self):
        self.sessions: Dict[str, Dict[str, Any]] = {}

    def create_session(self) -> str:
        sid = str(uuid.uuid4())
        self.sessions[sid] = {"history": [], "profile": {}}
        return sid

    def get(self, sid: str) -> Dict[str, Any]:
        return self.sessions.get(sid, {})

    def update(self, sid: str, key: str, value: Any) -> None:
        if sid not in self.sessions:
            self.sessions[sid] = {}
        self.sessions[sid][key] = value
    
    def append_history(self, sid: str, user_msg: str, assistant_msg: str) -> None:
        if sid not in self.sessions:
            self.create_session()
        hist: List[Dict[str, str]] = self.sessions[sid].setdefault("history", [])
        hist.append({"user": user_msg, "assistant": assistant_msg})
