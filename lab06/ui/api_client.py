import httpx        
from dataclasses import dataclass, field


@dataclass
class ChatResult:
    ok: bool
    answer: str = ""
    sources: list[dict] = field(default_factory=list)
    escalate: bool = False
    degraded: bool = False
    request_id: str = ""
    error: str = ""


class APIClient:
          def __init__(self, base_url: str = "http://127.0.0.1:8000"):
                    self._http = httpx.Client(
                    base_url=base_url,
                    timeout=10.0
          )

          def ask(self, message: str, session_id: str) -> ChatResult:
                    try:
                              r = self._http.post(
                              "/v1/chat",
                              json={
                              "message": message,
                              "session_id": session_id
                    }
            )
                              
                    except httpx.TimeoutException:
                              return ChatResult(
                ok=False,
                error="The assistant is taking too long. Please try again."
            )
                    except httpx.HTTPError:
                              return ChatResult(
                              ok=False,
                              error="Cannot reach the assistant. Is the backend running?"
            )

                    if r.status_code == 422:
                              return ChatResult(
                ok=False,
                error="Please type a question (1-2000 characters)."
            )

                    if r.status_code == 429:
                              return ChatResult(
                              ok=False,
                              error="Too many questions in a short time. Please wait a minute."
            )       
                    if r.status_code == 200:
                              data = r.json()
                              return ChatResult(
                              ok=True,
                              answer=data["answer"],
                              sources=data["sources"],
                              escalate=data["escalate"],
                              degraded=data["degraded"],
                              request_id=data["request_id"]
    )

                    return ChatResult(
    ok=False,
    error="Something went wrong. Please try again."
)
          def healthy(self) -> bool:
           try:
                    r = self._http.get("/health")
                    return r.status_code == 200
           except httpx.HTTPError:
                    return False
          def send_feedback(self, request_id: str, rating: int):
           try:
                    self._http.post(
            "/v1/feedback",
            json={
                "request_id": request_id,
                "rating": rating
            }
        )
           except httpx.HTTPError:
                    pass