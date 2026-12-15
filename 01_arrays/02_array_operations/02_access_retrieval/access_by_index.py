"""access_by_index module.

Array operations learning project.
Implementation and tests will be added here.
"""
from collections.abc import Sequence
from typing import TypeVar
from .._common import require_sequence,normalize_index
T=TypeVar("T")
def get_at(values: Sequence[T] , index: int) -> T:
  require_sequence(values)
  return values[normalize_index(index,len(values))]
  
