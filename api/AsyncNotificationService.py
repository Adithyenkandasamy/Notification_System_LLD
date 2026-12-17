from concurrent.futures import ThreadPoolExecutor

from model.Notification import Notification
from service.NotificationDispatcher import (
    NotificationDispatcher
)


class AsyncNotificationService:

    def __init__(
        self,
        dispatcher: NotificationDispatcher
    ):
        self._dispatcher = dispatcher
        self._executor = ThreadPoolExecutor(
            max_workers=10
        )

    def send_notification(
        self,
        notification: Notification
    ) -> None:

        self._executor.submit(
            self._dispatcher.dispatch,
            notification
        )

    def shutdown(self) -> None:
        self._executor.shutdown(
            wait=True
        )