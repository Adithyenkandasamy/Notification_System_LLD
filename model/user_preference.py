from dataclasses import dataclass
from typing import FrozenSet

from model.channel_type import ChannelType


@dataclass(frozen=True)
class UserPreference:
    user_id: str
    preferred_channels: FrozenSet[ChannelType]