"""initialize module.

Array operations learning project.
Implementation and tests will be added here.
"""
from collections.abc import Callable
from typing import TypeVar

T =TypeVar("T")

def initialize_array(length : int,value: T| None = None)-> list[T | None]:
  if isinstance(length,bool) or not isinstance(length ,int):
    raise TypeError("length must be an integer")
  if length < 0:
    raise ValueError("length must be non-negative")
  return [value for _ in range(length)]

def initialize_with(length:int,factory: Callable[[int]],T) -> list[T]:
  if isisntance(length,bool) or not isinstance(length,int):
    raise ValueError("length

