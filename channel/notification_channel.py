from abc import ABC, abstractmethod

from model.channel_type import ChannelType
from model.notification import Notification
from model.user_preference import UserPreference


class NotificationChannel(ABC):
    """Abstract base class for notification delivery channels."""

    @property
    @abstractmethod
    def channel_type(self) -> ChannelType:
        """Return the ChannelType handled by this channel."""

    @abstractmethod
    def send(self, notification: Notification, preference: UserPreference) -> bool:
        """Deliver the notification using the user's preference and return success status."""
