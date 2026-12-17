from channel.notification_channel import NotificationChannel
from model.channel_type import ChannelType
from model.notification import Notification
from model.user_preference import UserPreference


class PushNotificationChannel(NotificationChannel):
    """Sends notifications via push notification."""

    @property
    def channel_type(self) -> ChannelType:
        return ChannelType.PUSH

    def send(self, notification: Notification, preference: UserPreference) -> bool:
        if not preference.device_token:
            print(f"[PUSH] Skipped for user={notification.user_id}: no device token configured")
            return False

        print(
            f"[PUSH] To={preference.device_token} | Title='{notification.subject}' | "
            f"Body='{notification.message}' (id={notification.notification_id})"
        )
        return True
