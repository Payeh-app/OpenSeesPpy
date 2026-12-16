# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/types/vector.py.md
from __future__ import annotations

from typing import Iterable


class Vector:
  __slots__ = ("x", "y", "z")

  def __init__(self, x: float, y: float, z: float) -> None:
    self.x = float(x)
    self.y = float(y)
    self.z = float(z)

  @staticmethod
  def fromAny(value: object) -> "Vector":
    if isinstance(value, Vector):
      return value
    if isinstance(value, (tuple, list)) and len(value) == 3:
      return Vector(float(value[0]), float(value[1]), float(value[2]))
    raise TypeError(f"Cannot convert to Vector: {type(value)}")

  @staticmethod
  def crossProduct(vec1: "Vector" | Iterable[float], vec2: "Vector" | Iterable[float]) -> "Vector":
    x1, y1, z1 = Vector.fromAny(tuple(vec1)).toTuple()
    x2, y2, z2 = Vector.fromAny(tuple(vec2)).toTuple()
    x = y1 * z2 - z1 * y2
    y = z1 * x2 - x1 * z2
    z = x1 * y2 - y1 * x2
    return Vector(x, y, z)

  @staticmethod
  def dotProduct(vec1: "Vector" | Iterable[float], vec2: "Vector" | Iterable[float]) -> float:
    x1, y1, z1 = Vector.fromAny(tuple(vec1)).toTuple()
    x2, y2, z2 = Vector.fromAny(tuple(vec2)).toTuple()
    return x1 * x2 + y1 * y2 + z1 * z2

  def toList(self) -> list[float]:
    return [self.x, self.y, self.z]

  def toTuple(self) -> tuple[float, float, float]:
    return (self.x, self.y, self.z)

  def toNdm(self, ndm: int) -> list[float]:
    return self.toList()[:ndm]

  def __iter__(self):
    return iter((self.x, self.y, self.z))

  def __getitem__(self, idx: int) -> float:
    return (self.x, self.y, self.z)[idx]

  def __len__(self) -> int:
    return 3

  def __neg__(self) -> "Vector":
    return Vector(-self.x, -self.y, -self.z)

  def __add__(self, other: "Vector" | Iterable[float]) -> "Vector":
    o = Vector.fromAny(tuple(other))
    return Vector(self.x + o.x, self.y + o.y, self.z + o.z)

  def __sub__(self, other: "Vector" | Iterable[float]) -> "Vector":
    o = Vector.fromAny(tuple(other))
    return Vector(self.x - o.x, self.y - o.y, self.z - o.z)

  def __mul__(self, other: float) -> "Vector":
    s = float(other)
    return Vector(self.x * s, self.y * s, self.z * s)

  def __rmul__(self, other: float) -> "Vector":
    return self * other

  def __truediv__(self, other: float) -> "Vector":
    s = float(other)
    return Vector(self.x / s, self.y / s, self.z / s)

  def __eq__(self, other: object) -> bool:
    if isinstance(other, Vector):
      return self.x == other.x and self.y == other.y and self.z == other.z
    if isinstance(other, (list, tuple)) and len(other) == 3:
      return self.x == other[0] and self.y == other[1] and self.z == other[2]
    return NotImplemented

  def norm(self) -> float:
    return (self.x * self.x + self.y * self.y + self.z * self.z) ** 0.5

  def __repr__(self) -> str:
    return f"Vector(x={self.x}, y={self.y}, z={self.z})"


def as_seq(value: Vector | Iterable[float] | None) -> list[float] | None:
  if value is None:
    return None
  if isinstance(value, Vector):
    return value.toList()
  return list(value)
