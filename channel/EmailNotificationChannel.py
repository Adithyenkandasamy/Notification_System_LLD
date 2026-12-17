from channel.NotificationChannel import (
    NotificationChannel
)
from model.Notification import Notification


class EmailNotificationChannel(NotificationChannel):

    def send(self, notification: Notification) -> None:
        print(
            f"Sending EMAIL to user "
            f"{notification.user_id}: "
            f"{notification.message}"
        )