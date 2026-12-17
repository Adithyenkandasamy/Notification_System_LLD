from factory.notification_channel_factory import NotificationChannelFactory
from model.channel_type import ChannelType
from model.notification import Notification
from service.user_preference_service import UserPreferenceService


class NotificationDispatcher:
    """Resolves user preferences and dispatches notifications across enabled channels."""

    def __init__(
        self,
        preference_service: UserPreferenceService,
        channel_factory: NotificationChannelFactory,
    ) -> None:
        self._preference_service = preference_service
        self._channel_factory = channel_factory

    def dispatch(self, notification: Notification) -> dict[ChannelType, bool]:
        """Dispatch notification to requested (or all enabled) channels for the user."""
        preference = self._preference_service.get_preference(notification.user_id)
        if preference is None:
            print(f"[DISPATCH] No preferences found for user={notification.user_id}")
            return {}

        target_channels = (
            notification.channels if notification.channels else list(preference.enabled_channels)
        )

        results: dict[ChannelType, bool] = {}
        for channel_type in target_channels:
            if not preference.is_channel_enabled(channel_type):
                print(
                    f"[DISPATCH] Channel {channel_type.value} is disabled for "
                    f"user={notification.user_id}"
                )
                results[channel_type] = False
                continue

            channel = self._channel_factory.get_channel(channel_type)
            results[channel_type] = channel.send(notification, preference)

        return results
