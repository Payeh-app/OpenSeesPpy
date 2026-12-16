# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/modelDmnsn.py.md
from __future__ import annotations

from enum import Enum

from ..common import DirType


class ModelDmnsn(Enum):
  twoD = 1
  thrD = 2
  planThrD = 3

  def ndm(self) -> int:
    """Number of dimensions for OpenSees ``-ndm`` (2 or 3)."""
    return 2 if self == ModelDmnsn.twoD else 3

  def ndf(self) -> int:
    """Number of DOFs per node for OpenSees ``-ndf``."""
    return 3 if self == ModelDmnsn.twoD else 6

  def fixedUpDir(self) -> DirType | None:
    """Return the mandated up direction, or ``None`` when the user must choose."""
    if self == ModelDmnsn.twoD:
      return DirType.Y
    if self == ModelDmnsn.planThrD:
      return DirType.Z
    return None

  @classmethod
  def from_public(cls, public: dict) -> "ModelDmnsn":
    """Derive dimType from L1 public dict (numDims, nBaysY)."""
    num_dims = public.get("numDims", 2)
    if num_dims == 2:
      return cls.twoD
    n_bays_y = public.get("nBaysY", 0)
    return cls.planThrD if n_bays_y == 0 else cls.thrD


def resolveUpDir(numDmnsn: ModelDmnsn, upDir: DirType | None) -> DirType | None:
  fixed = numDmnsn.fixedUpDir()
  if fixed is not None:
    up_val = getattr(upDir, "value", str(upDir) if upDir is not None else None)
    if up_val is not None and up_val != fixed.value:
      raise ValueError(
        f"{numDmnsn.name} models require upDir {fixed.value}; got {up_val}"
      )
    return fixed
  up_val = getattr(upDir, "value", str(upDir) if upDir is not None else None)
  if up_val not in ("Y", "Z"):
    raise ValueError("thrD models require upDir Y or Z")
  return DirType.Y if up_val == "Y" else DirType.Z


def outOfPlaneDofs(upDir: DirType) -> list[int]:
  """
  Out-of-plane DOF indices (1-based) for a 6-dof planarThrD node.

  In-plane axes are the two coordinates perpendicular to ``upDir``.
  """
  if upDir == DirType.Z:
    return [3, 4, 5]
  if upDir == DirType.Y:
    return [2, 4, 6]
  raise ValueError(f"upDir must be Y or Z for planarThrD; got {upDir.value}")


def outOfPlaneDofFixes(upDir: DirType, restrained: bool = True) -> list[tuple[int, bool]]:
  """``SpConstraint`` dof/restraint pairs for out-of-plane motion in ``planThrD``."""
  return [(dof, restrained) for dof in outOfPlaneDofs(upDir)]


def rigidDiaphragmDir(numDmnsn: ModelDmnsn, upDir: DirType | None) -> int:
  """OpenSees ``rigidDiaphragm`` direction from model dimension and upDir."""
  if numDmnsn == ModelDmnsn.twoD:
    return 2
  if upDir is None:
    raise ValueError("upDir is required for rigidDiaphragm in thrD/planThrD models")
  return {DirType.X: 1, DirType.Y: 2, DirType.Z: 3}[upDir]
