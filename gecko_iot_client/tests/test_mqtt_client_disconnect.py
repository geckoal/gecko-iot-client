"""Unit tests for MqttClient.disconnect()."""

import sys
import unittest
from pathlib import Path
from unittest.mock import Mock

# Add src to path for direct imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from gecko_iot_client.transporters.mqtt.client import MqttClient  # noqa: E402


class TestMqttClientDisconnect(unittest.TestCase):
    """disconnect() must release the native client in every connection state."""

    def _client_with_native(self, connected: bool):
        client = MqttClient()
        native = Mock()
        client._client = native
        client._connected = connected
        return client, native

    def test_disconnect_stops_connected_client(self):
        client, native = self._client_with_native(connected=True)
        native.stop.side_effect = lambda: setattr(client, "_connected", False)

        client.disconnect()

        native.stop.assert_called_once()
        self.assertIsNone(client._client)

    def test_disconnect_stops_client_after_connection_dropped(self):
        client, native = self._client_with_native(connected=False)

        client.disconnect()

        native.stop.assert_called_once()
        self.assertIsNone(client._client)
        self.assertFalse(client.is_connected())

    def test_disconnect_without_client_is_a_noop(self):
        client = MqttClient()

        client.disconnect()

        self.assertIsNone(client._client)


if __name__ == "__main__":
    unittest.main()
