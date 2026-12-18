"""update_element module.

Array operations learning project.
Implementation and tests will be added here.
"""
from collection.abc import MutableSequence
from typing import TypeVar
from .._common import require_mutable_sequence,normalizatio
def update_at(values: MutableSequence[T], index:int ,value: T) -> T:
  require_mutable_sequence(values)
  i = normalize_index(index,len(values))
  previous = values[i]
  values[i]=value
  return previous
  
