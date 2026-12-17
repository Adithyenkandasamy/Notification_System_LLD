from api.NotificationService import (
    NotificationService
)
from api.AsyncNotificationService import (
    AsyncNotificationService
)
from model.ChannelType import ChannelType
from model.Notification import Notification
from model.UserPreference import (
    UserPreference
)
from service.NotificationDispatcher import (
    NotificationDispatcher
)
from service.UserPreferenceService import (
    UserPreferenceService
)


def main() -> None:

    preference_service = UserPreferenceService()

    preference_service.save_preference(
        UserPreference(
            user_id="user123",
            preferred_channels=frozenset({
                ChannelType.EMAIL,
                ChannelType.SMS
            })
        )
    )

    dispatcher = NotificationDispatcher(
        preference_service
    )

    async_service = AsyncNotificationService(
        dispatcher
    )

    service = NotificationService(
        dispatcher
    )

    notification = Notification(
        user_id="user123",
        message="Your order has been shipped!"
    )

    service.send_notification(notification)

    async_service.send_notification(notification)

    async_service.shutdown()


if __name__ == "__main__":
    main()