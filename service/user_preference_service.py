from threading import Lock

from model.channel_type import ChannelType
from model.user_preference import UserPreference


class UserPreferenceService:
    """Thread-safe in-memory store for managing user notification preferences."""

    def __init__(self) -> None:
        self._preferences: dict[str, UserPreference] = {}
        self._lock = Lock()

    def set_preference(self, preference: UserPreference) -> None:
        """Create or replace a user's notification preference."""
        with self._lock:
            self._preferences[preference.user_id] = preference

    def get_preference(self, user_id: str) -> UserPreference | None:
        """Return the preference for user_id, or None if not configured."""
        with self._lock:
            return self._preferences.get(user_id)

    def enable_channel(self, user_id: str, channel: ChannelType) -> None:
        """Enable a notification channel for an existing user."""
        with self._lock:
            preference = self._require_preference(user_id)
            preference.enabled_channels.add(channel)

    def disable_channel(self, user_id: str, channel: ChannelType) -> None:
        """Disable a notification channel for an existing user."""
        with self._lock:
            preference = self._require_preference(user_id)
            preference.enabled_channels.discard(channel)

    def _require_preference(self, user_id: str) -> UserPreference:
        preference = self._preferences.get(user_id)
        if preference is None:
            raise KeyError(f"No preferences found for user_id={user_id}")
        return preference
