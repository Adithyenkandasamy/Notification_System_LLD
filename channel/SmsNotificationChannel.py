from channel.NotificationChannel import (
    NotificationChannel
)
from model.Notification import Notification


class SmsNotificationChannel(NotificationChannel):

    def send(self, notification: Notification) -> None:
        print(
            f"Sending SMS to user "
            f"{notification.user_id}: "
            f"{notification.message}"
        )