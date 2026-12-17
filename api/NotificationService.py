from model.Notification import Notification
from service.NotificationDispatcher import (
    NotificationDispatcher
)


class NotificationService:

    def __init__(
        self,
        dispatcher: NotificationDispatcher
    ):
        self._dispatcher = dispatcher

    def send_notification(
        self,
        notification: Notification
    ) -> None:

        self._dispatcher.dispatch(notification)