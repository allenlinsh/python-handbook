from unittest.mock import Mock

import pytest

from exercises.ex12_managed_resource import managed


def test_acquisition_waits_until_entry():
    resource = Mock()
    acquire = Mock(return_value=resource)
    manager = managed(acquire)
    acquire.assert_not_called()
    with manager as active:
        assert active is resource
        acquire.assert_called_once_with()
        resource.close.assert_not_called()
    resource.close.assert_called_once_with()


def test_failure_in_body_still_closes_and_propagates():
    resource = Mock()
    failure = LookupError("write failed")
    with pytest.raises(LookupError) as captured:
        with managed(lambda: resource):
            raise failure
    assert captured.value is failure
    resource.close.assert_called_once_with()


def test_open_failure_never_enters_body():
    failure = OSError("file unavailable")
    acquire = Mock(side_effect=failure)
    with pytest.raises(OSError) as captured:
        with managed(acquire):
            pytest.fail("A failed acquire should prevent entry.")
    assert captured.value is failure
    acquire.assert_called_once_with()
