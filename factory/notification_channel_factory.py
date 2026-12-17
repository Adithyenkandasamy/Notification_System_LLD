from channel.email_notification_channel import EmailNotificationChannel
from channel.notification_channel import NotificationChannel
from channel.push_notification_channel import PushNotificationChannel
from channel.sms_notification_channel import SmsNotificationChannel
from model.channel_type import ChannelType


class NotificationChannelFactory:
    """Factory and registry for resolving NotificationChannel instances by ChannelType."""

    def __init__(self) -> None:
        self._channels: dict[ChannelType, NotificationChannel] = {
            ChannelType.EMAIL: EmailNotificationChannel(),
            ChannelType.SMS: SmsNotificationChannel(),
            ChannelType.PUSH: PushNotificationChannel(),
        }

    def register_channel(self, channel: NotificationChannel) -> None:
        """Register or override a channel implementation."""
        self._channels[channel.channel_type] = channel

    def get_channel(self, channel_type: ChannelType) -> NotificationChannel:
        """Return the NotificationChannel for the given ChannelType."""
        channel = self._channels.get(channel_type)
        if channel is None:
            raise ValueError(f"Unsupported notification channel: {channel_type}")
        return channel
