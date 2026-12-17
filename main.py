from pathlib import Path
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from api.async_notification_service import AsyncNotificationService
from api.notification_service import NotificationService
from factory.notification_channel_factory import NotificationChannelFactory
from model.channel_type import ChannelType
from model.notification import Notification
from model.user_preference import UserPreference
from service.notification_dispatcher import NotificationDispatcher
from service.user_preference_service import UserPreferenceService


def main() -> None:
    preference_service = UserPreferenceService()
    channel_factory = NotificationChannelFactory()
    dispatcher = NotificationDispatcher(preference_service, channel_factory)

    sync_service = NotificationService(dispatcher)

    preference_service.set_preference(
        UserPreference(
            user_id="user-1",
            enabled_channels={ChannelType.EMAIL, ChannelType.PUSH},
            email="alice@example.com",
            phone_number="+15550100",
            device_token="device-token-abc",
        )
    )
    preference_service.set_preference(
        UserPreference(
            user_id="user-2",
            enabled_channels={ChannelType.SMS},
            phone_number="+15550199",
        )
    )

    print("=== Synchronous Notification ===")
    sync_notification = Notification(
        user_id="user-1",
        subject="Order Shipped",
        message="Your order #1234 has shipped.",
        channels=[ChannelType.EMAIL, ChannelType.SMS, ChannelType.PUSH],
    )
    sync_results = sync_service.send_notification(sync_notification)
    print("Sync results:", {k.value: v for k, v in sync_results.items()})

    print("\n=== Asynchronous Notifications ===")
    with AsyncNotificationService(dispatcher, max_workers=2) as async_service:
        future_1 = async_service.send_notification_async(
            Notification(
                user_id="user-2",
                subject="OTP Code",
                message="Your verification code is 482910.",
            )
        )
        future_2 = async_service.send_notification_async(
            Notification(
                user_id="user-1",
                subject="Weekly Digest",
                message="Here is your weekly activity summary.",
                channels=[ChannelType.EMAIL],
            )
        )

        print("Async user-2 results:", {k.value: v for k, v in future_1.result().items()})
        print("Async user-1 results:", {k.value: v for k, v in future_2.result().items()})


if __name__ == "__main__":
    main()
