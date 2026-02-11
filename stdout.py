import sys
import io
from contextlib import contextmanager
from typing import ContextManager

@contextmanager
def capture_stdout() -> ContextManager: 
    '''
    redirects stdout to a StringIO object
    '''
    original_stdout = sys.stdout
    sys.stdout = io.StringIO()

    try:
        yield sys.stdout
    finally:
        sys.stdout = original_stdout


def main() -> None:
    with capture_stdout() as s:
        print("hello")
        captured = s.getvalue()

    print(capture_stdout())
    print("goodbye")
    print(captured)

if __name__ == "__main__":
    main()