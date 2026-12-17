from dataclasses import dataclass
from typing import FrozenSet

from model import ChannelType


@dataclass(frozen=True)
class UserPreference:
    user_id: str
    preferred_channels: FrozenSet[ChannelType]