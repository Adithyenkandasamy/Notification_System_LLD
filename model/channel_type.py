from enum import Enum


class ChannelType(Enum):
    """Supported notification delivery channels."""

    EMAIL = "EMAIL"
    SMS = "SMS"
    PUSH = "PUSH"
