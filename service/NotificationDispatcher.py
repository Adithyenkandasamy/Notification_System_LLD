from channel.NotificationChannel import (
    NotificationChannel
)
from factory.NotificationChannelFactory import (
    NotificationChannelFactory
)
from model.Notification import Notification
from service.UserPreferenceService import (
    UserPreferenceService
)


class NotificationDispatcher:

    def __init__(
        self,
        preference_service: UserPreferenceService
    ):
        self._preference_service = preference_service

    def dispatch(
        self,
        notification: Notification
    ) -> None:

        preference = self._preference_service.get_preference(
            notification.user_id
        )

        channels = preference.preferred_channels

        for channel_type in channels:

            channel: NotificationChannel = (
                NotificationChannelFactory.get_channel(
                    channel_type
                )
            )

            channel.send(notification)