"""access_by_position module.

Array operations learning project.
Implementation and tests will be added here.
"""
from collections.abc import Sequence
from typing import TypeVar
from .._common import require_sequence
T=TypeVar("T")

def get_at_positon(values: Sequence[T],postion: int) -> T:
  require_sequence(values)
  if isinstance(position,bool) or not isinstance(position, int):
    raise TypeError("postion must be an integer")
  return values[position-1]
