import unittest
from unittest.mock import Mock

from exercises.ex12_managed_resource import managed


class ManagedResourceTests(unittest.TestCase):
    def test_acquisition_waits_until_entry(self):
        resource = Mock()
        acquire = Mock(return_value=resource)
        manager = managed(acquire)
        acquire.assert_not_called()
        with manager as active:
            self.assertIs(active, resource)
            acquire.assert_called_once_with()
            resource.close.assert_not_called()
        resource.close.assert_called_once_with()

    def test_failure_in_body_still_closes_and_propagates(self):
        resource = Mock()
        failure = LookupError("write failed")
        with self.assertRaises(LookupError) as captured:
            with managed(lambda: resource):
                raise failure
        self.assertIs(captured.exception, failure)
        resource.close.assert_called_once_with()

    def test_open_failure_never_enters_body(self):
        failure = OSError("file unavailable")
        acquire = Mock(side_effect=failure)
        with self.assertRaises(OSError) as captured:
            with managed(acquire):
                self.fail("A failed acquire should prevent entry.")
        self.assertIs(captured.exception, failure)
        acquire.assert_called_once_with()
