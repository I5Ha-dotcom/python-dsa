"""create module.

Array operations learning project.
Implementation and tests will be added here.
"""
from collections.abc import Iterable
from typing import TypeVar

T = TypeVar("T")

def create_array(values: Iterable[T] = ()) -> list[T]:
    """Materialize an iterable as a new list."""
    return list(values)

if __name__ == "__main__":
  print(create_array(range(5)))
