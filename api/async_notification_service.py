from concurrent.futures import Future, ThreadPoolExecutor

from model.channel_type import ChannelType
from model.notification import Notification
from service.notification_dispatcher import NotificationDispatcher


class AsyncNotificationService:
    """Asynchronous facade for sending notifications via a worker thread pool."""

    def __init__(
        self,
        dispatcher: NotificationDispatcher,
        max_workers: int = 4,
    ) -> None:
        self._dispatcher = dispatcher
        self._executor = ThreadPoolExecutor(max_workers=max_workers)

    def send_notification_async(
        self, notification: Notification
    ) -> Future[dict[ChannelType, bool]]:
        """Submit a notification for asynchronous dispatch and return a Future."""
        return self._executor.submit(self._dispatcher.dispatch, notification)

    def shutdown(self, wait: bool = True) -> None:
        """Shut down the underlying thread pool."""
        self._executor.shutdown(wait=wait)

    def __enter__(self) -> "AsyncNotificationService":
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.shutdown(wait=True)
