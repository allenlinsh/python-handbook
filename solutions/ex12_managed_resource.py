"""Worked solution for 12 · Manage a resource."""

from contextlib import contextmanager


@contextmanager
def managed(open_resource):
    resource = open_resource()
    try:
        yield resource
    finally:
        resource.close()
