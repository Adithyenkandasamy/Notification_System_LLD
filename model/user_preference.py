from dataclasses import dataclass, field

from model.channel_type import ChannelType


@dataclass
class UserPreference:
    """Stores a user's enabled notification channels and contact endpoints."""

    user_id: str
    enabled_channels: set[ChannelType] = field(default_factory=set)
    email: str | None = None
    phone_number: str | None = None
    device_token: str | None = None

    def is_channel_enabled(self, channel: ChannelType) -> bool:
        """Return True if the given channel is enabled for this user."""
        return channel in self.enabled_channels
