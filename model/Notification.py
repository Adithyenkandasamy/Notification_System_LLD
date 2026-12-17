from dataclasses import dataclass


@dataclass(frozen=True)
class Notification:
    user_id: str
    message: str