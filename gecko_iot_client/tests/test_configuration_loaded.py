"""Unit tests for GeckoIotClient configuration handling."""

import sys
import unittest
from pathlib import Path
from unittest.mock import Mock

# Add src to path for direct imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from gecko_iot_client import GeckoIotClient  # noqa: E402


class TestConfigurationLoaded(unittest.TestCase):
    """Configuration callbacks must survive an empty device answer."""

    def setUp(self):
        self.transporter = Mock()
        self.client = GeckoIotClient("monitor-1", self.transporter)

    def test_none_configuration_does_not_raise(self):
        with self.assertLogs("GeckoIotClient", level="WARNING"):
            self.client._on_configuration_loaded(None)

        self.assertEqual(self.client._configuration, {})

    def test_none_configuration_still_loads_state(self):
        with self.assertLogs("GeckoIotClient", level="WARNING"):
            self.client._on_configuration_loaded(None)

        self.transporter.load_state.assert_called_once()

    def test_configuration_without_zones_is_accepted(self):
        self.client._on_configuration_loaded({})

        self.assertEqual(self.client._configuration, {})
        self.transporter.load_state.assert_called_once()


if __name__ == "__main__":
    unittest.main()
