from channel.notification_channel import NotificationChannel
from model.channel_type import ChannelType
from model.notification import Notification
from model.user_preference import UserPreference


class EmailNotificationChannel(NotificationChannel):
    """Sends notifications via email."""

    @property
    def channel_type(self) -> ChannelType:
        return ChannelType.EMAIL

    def send(self, notification: Notification, preference: UserPreference) -> bool:
        if not preference.email:
            print(f"[EMAIL] Skipped for user={notification.user_id}: no email configured")
            return False

        print(
            f"[EMAIL] To={preference.email} | Subject='{notification.subject}' | "
            f"Body='{notification.message}' (id={notification.notification_id})"
        )
        return True
