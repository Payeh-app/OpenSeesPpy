# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/analysis.py.md
from __future__ import annotations

from typing import Any, Sequence

from ..OpenSeesXpy import OpenSeesXpy
from .base import OpsObject


class _AnalysisSingleton(OpsObject):
  """Tagless OpenSees analysis configuration object."""

  def __init__(self) -> None:
    self._tag = 0

  @property
  def tag(self) -> int:
    return 0

  @classmethod
  def className(cls) -> str:
    raise NotImplementedError


class Constraints(_AnalysisSingleton):
  def __init__(self, cstrType: str) -> None:
    super().__init__()
    self.cstrType = cstrType

  @classmethod
  def className(cls) -> str:
    return "Constraints"

  def create(self) -> int:
    OpenSeesXpy.constraints(self.cstrType)
    return 0


class Numberer(_AnalysisSingleton):
  def __init__(self, numbererType: str) -> None:
    super().__init__()
    self.numbererType = numbererType

  @classmethod
  def className(cls) -> str:
    return "Numberer"

  def create(self) -> int:
    OpenSeesXpy.numberer(self.numbererType)
    return 0


class System(_AnalysisSingleton):
  def __init__(self, args: Sequence[Any]) -> None:
    super().__init__()
    self.args = list(args)

  @classmethod
  def className(cls) -> str:
    return "System"

  def create(self) -> int:
    OpenSeesXpy.system(*self.args)
    return 0


class Test(_AnalysisSingleton):
  def __init__(self, testType: str, args: Sequence[Any] = ()) -> None:
    super().__init__()
    self.testType = testType
    self.args = list(args)

  @classmethod
  def className(cls) -> str:
    return "Test"

  def create(self) -> int:
    OpenSeesXpy.test(self.testType, *self.args)
    return 0


class Algorithm(_AnalysisSingleton):
  def __init__(self, algoType: str, args: Sequence[Any] = ()) -> None:
    super().__init__()
    self.algoType = algoType
    self.args = list(args)

  @classmethod
  def className(cls) -> str:
    return "Algorithm"

  def create(self) -> int:
    OpenSeesXpy.algorithm(self.algoType, *self.args)
    return 0


class Integrator(_AnalysisSingleton):
  def __init__(self, integType: str, args: Sequence[Any] = ()) -> None:
    super().__init__()
    self.integType = integType
    self.args = list(args)

  @classmethod
  def className(cls) -> str:
    return "Integrator"

  def create(self) -> int:
    OpenSeesXpy.integrator(self.integType, *self.args)
    return 0


class Analysis(_AnalysisSingleton):
  def __init__(self, analysisType: str) -> None:
    super().__init__()
    self.analysisType = analysisType

  @classmethod
  def className(cls) -> str:
    return "Analysis"

  def create(self) -> int:
    OpenSeesXpy.analysis(self.analysisType)
    return 0
