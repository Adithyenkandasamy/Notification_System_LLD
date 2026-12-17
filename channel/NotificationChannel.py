from abc import ABC, abstractmethod

from model.Notification import Notification


class NotificationChannel(ABC):

    @abstractmethod
    def send(self, notification: Notification) -> None:
        pass