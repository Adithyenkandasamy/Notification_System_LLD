from dataclasses import dataclass, field
from datetime import datetime, timezone
import uuid

from model.channel_type import ChannelType


@dataclass(frozen=True)
class Notification:
    """Represents a notification payload targeted at a user."""

    user_id: str
    subject: str
    message: str
    channels: list[ChannelType] = field(default_factory=list)
    notification_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
