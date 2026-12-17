from model.channel_type import ChannelType
from model.notification import Notification
from service.notification_dispatcher import NotificationDispatcher


class NotificationService:
    """Synchronous facade for sending notifications."""

    def __init__(self, dispatcher: NotificationDispatcher) -> None:
        self._dispatcher = dispatcher

    def send_notification(self, notification: Notification) -> dict[ChannelType, bool]:
        """Send a notification synchronously and return per-channel delivery results."""
        return self._dispatcher.dispatch(notification)
