"""12 · Manage a resource

Implement managed(open_resource) for use in a with statement. The argument is
a zero-argument callable that returns an object with close(). Acquire the
object on entry, give that same object to the with block, and close it once
when the block exits, including when the block raises. Preserve the original
exception if cleanup succeeds. If opening fails, propagate that error.

Example: with managed(open_log) as log: log.write("ready")
Predict when open_log and log.close run if write raises an exception.

Entering the with block calls open_log. If log.write() raises an exception, then the manager calls log.close().

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-12

https://docs.python.org/3/library/contextlib.html#contextlib.contextmanager
"""

from contextlib import contextmanager


@contextmanager
def managed(open_resource):
    content = open_resource()
    try:
        yield content
    finally:
        content.close()
