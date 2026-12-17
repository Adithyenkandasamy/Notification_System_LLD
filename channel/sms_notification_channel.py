from channel.notification_channel import NotificationChannel
from model.channel_type import ChannelType
from model.notification import Notification
from model.user_preference import UserPreference


class SmsNotificationChannel(NotificationChannel):
    """Sends notifications via SMS."""

    @property
    def channel_type(self) -> ChannelType:
        return ChannelType.SMS

    def send(self, notification: Notification, preference: UserPreference) -> bool:
        if not preference.phone_number:
            print(f"[SMS] Skipped for user={notification.user_id}: no phone number configured")
            return False

        print(
            f"[SMS] To={preference.phone_number} | Message='{notification.message}' "
            f"(id={notification.notification_id})"
        )
        return True
