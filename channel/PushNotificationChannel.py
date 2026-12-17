from channel.NotificationChannel import (
    NotificationChannel
)
from model.Notification import Notification


class PushNotificationChannel(NotificationChannel):

    def send(self, notification: Notification) -> None:
        print(
            f"Sending PUSH to user "
            f"{notification.user_id}: "
            f"{notification.message}"
        )