from threading import Lock

from model.UserPreference import ChannelType
from model.UserPreference import UserPreference


class UserPreferenceService:

    def __init__(self):
        self._preferences: dict[str, UserPreference] = {}
        self._lock = Lock()

    def save_preference(
        self,
        preference: UserPreference
    ) -> None:

        with self._lock:
            self._preferences[preference.user_id] = preference

    def get_preference(
        self,
        user_id: str
    ) -> UserPreference:

        with self._lock:
            return self._preferences.get(
                user_id,
                UserPreference(
                    user_id=user_id,
                    preferred_channels=frozenset({
                        ChannelType.EMAIL
                    })
                )
            )