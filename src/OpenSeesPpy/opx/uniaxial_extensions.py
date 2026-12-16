# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/opx/uniaxial_extensions.py.md
"""Hand-maintained opx wrappers for OpenSeesPpy extension uniaxialMaterial types."""

from __future__ import annotations

from typing import Any, Sequence

from ..OpenSeesXpy import OpenSeesXpy
from ..generalizedimk_args import parse_generalizedimk_mat_args, validate_generalizedimk_params
from .base import MatUsage
from .geo import GeoObject
from .materials import Material


class ConfinedConcreteMat(Material):
  """Confined concrete per OpenSeesPpy ``ConfinedConcrete`` command."""

  def __init__(
    self,
    usage: MatUsage,
    geoSource: GeoObject,
    fc0: float,
    epsc0: float,
    fcu: float,
    Lambda: float,
    ft: float,
    Ets: float,
    section_args: Sequence[Any] | None = None,
  ) -> None:
    """
    Args:
      fc0: unconfined concrete strength
      epsc0: strain at peak unconfined strength
      fcu: crushing strength
      Lambda: ratio between unloading slope at original strength and initial slope
      ft: tensile strength
      Ets: tension softening stiffness
      section_args: ``-beam`` or ``-column`` (and optional ``-wrap``) tokens and values
    """
    super().__init__(usage, geoSource)
    self.fc0 = fc0
    self.epsc0 = epsc0
    self.fcu = fcu
    self.Lambda = Lambda
    self.ft = ft
    self.Ets = Ets
    self.section_args = list(section_args or [])

  @classmethod
  def className(cls) -> str:
    return "ConfinedConcrete"

  def create(self) -> int:
    OpenSeesXpy.uniaxialMaterial.ConfinedConcrete(
      self.tag,
      self.fc0,
      self.epsc0,
      self.fcu,
      self.Lambda,
      self.ft,
      self.Ets,
      *self.section_args,
    )
    return self.tag

  @classmethod
  def from_mat_args(
    cls,
    usage: MatUsage,
    geoSource: GeoObject,
    mat_args: Sequence[Any],
  ) -> ConfinedConcreteMat:
    if len(mat_args) < 6:
      raise ValueError(f"ConfinedConcrete mat_args requires at least 6 values; got {len(mat_args)}")
    fc0, epsc0, fcu, lam, ft, ets = mat_args[:6]
    return cls(
      usage=usage,
      geoSource=geoSource,
      fc0=float(fc0),
      epsc0=float(epsc0),
      fcu=float(fcu),
      Lambda=float(lam),
      ft=float(ft),
      Ets=float(ets),
      section_args=list(mat_args[6:]),
    )


class GeneralizedIMKMat(Material):
  """GeneralizedIMK per OpenSeesPpy backbone / deterioration syntax."""

  def __init__(
    self,
    usage: MatUsage,
    geoSource: GeoObject,
    posBackBone: Sequence[float],
    negBackBone: Sequence[float] | None = None,
    *,
    posGap: float | None = None,
    negGap: float | None = None,
    sigInit: float | None = None,
    gamaS: float | None = None,
    cS: float | None = None,
    gamaK: float | None = None,
    cK: float | None = None,
    r0: float | None = None,
    r1: float | None = None,
    r2: float | None = None,
    rate: Sequence[float] | None = None,
    posCyclic: Sequence[str | float] | None = None,
    negCyclic: Sequence[str | float] | None = None,
    printFailure: int | None = None,
  ) -> None:
    """
    Args:
      posBackBone: positive backbone deformation/force pairs
      negBackBone: optional negative backbone deformation/force pairs
      posGap: optional positive gap (>= 0.0)
      negGap: optional negative gap (<= 0.0, requires negBackBone)
      sigInit: optional initial stress
      gamaS: optional strength deterioration rate
      cS: optional strength deterioration reference
      gamaK: optional stiffness deterioration rate
      cK: optional stiffness deterioration reference
      r0: optional transition parameter
      r1: optional transition parameter
      r2: optional transition parameter
      rate: optional 5 or 6 rate parameters
      posCyclic: optional tokens after ``-posCyclic``
      negCyclic: optional tokens after ``-negCyclic``
      printFailure: optional ``-printFailure`` flag value
    """
    validate_generalizedimk_params(
      posBackBone,
      negBackBone,
      posGap=posGap,
      negGap=negGap,
      sigInit=sigInit,
      gamaS=gamaS,
      cS=cS,
      gamaK=gamaK,
      cK=cK,
      r0=r0,
      r1=r1,
      r2=r2,
      rate=rate,
      posCyclic=posCyclic,
      negCyclic=negCyclic,
    )
    super().__init__(usage, geoSource)
    self.posBackBone = list(posBackBone)
    self.negBackBone = list(negBackBone) if negBackBone is not None else None
    self.posGap = posGap
    self.negGap = negGap
    self.sigInit = sigInit
    self.gamaS = gamaS
    self.cS = cS
    self.gamaK = gamaK
    self.cK = cK
    self.r0 = r0
    self.r1 = r1
    self.r2 = r2
    self.rate = list(rate) if rate is not None else None
    self.posCyclic = list(posCyclic) if posCyclic is not None else None
    self.negCyclic = list(negCyclic) if negCyclic is not None else None
    self.printFailure = printFailure

  @classmethod
  def className(cls) -> str:
    return "GeneralizedIMK"

  def create(self) -> int:
    OpenSeesXpy.uniaxialMaterial.GeneralizedIMK(
      self.tag,
      self.posBackBone,
      self.negBackBone,
      posGap=self.posGap,
      negGap=self.negGap,
      sigInit=self.sigInit,
      gamaS=self.gamaS,
      cS=self.cS,
      gamaK=self.gamaK,
      cK=self.cK,
      r0=self.r0,
      r1=self.r1,
      r2=self.r2,
      rate=self.rate,
      posCyclic=self.posCyclic,
      negCyclic=self.negCyclic,
      printFailure=self.printFailure,
    )
    return self.tag

  @classmethod
  def from_mat_args(
    cls,
    usage: MatUsage,
    geoSource: GeoObject,
    mat_args: Sequence[Any],
  ) -> GeneralizedIMKMat:
    return cls(usage=usage, geoSource=geoSource, **parse_generalizedimk_mat_args(mat_args))


class Steel05Mat(Material):
  """Removed — use Steel02."""

  def __init__(
    self,
    usage: MatUsage,
    geoSource: GeoObject,
    Fy: float,
    E0: float,
    b: float,
    R0: float,
    cR1: float,
    cR2: float,
    a1: float,
    a2: float,
    a3: float,
    a4: float,
    extra: Sequence[float] | None = None,
  ) -> None:
    raise ValueError("Steel05Mat is removed; use Steel02")

  @classmethod
  def className(cls) -> str:
    return "Steel05"

  def create(self) -> int:
    raise ValueError("Steel05Mat is removed; use Steel02")

  @classmethod
  def from_mat_args(
    cls,
    usage: MatUsage,
    geoSource: GeoObject,
    mat_args: Sequence[Any],
  ) -> Steel05Mat:
    raise ValueError("Steel05Mat is removed; use Steel02")


class ModIMKPeakOrientedMat(Material):
  """ModIMKPeakOriented hysteretic material."""

  def __init__(
    self,
    usage: MatUsage,
    geoSource: GeoObject,
    K0: float,
    as_Plus: float,
    as_Neg: float,
    My_Plus: float,
    My_Neg: float,
    Lamda_S: float,
    Lamda_C: float,
    Lamda_A: float,
    Lamda_K: float,
    c_S: float,
    c_C: float,
    c_A: float,
    c_K: float,
    theta_p_Plus: float,
    theta_p_Neg: float,
    theta_pc_Plus: float,
    theta_pc_Neg: float,
    Res_Pos: float,
    Res_Neg: float,
    theta_u_Plus: float,
    theta_u_Neg: float,
    D_Plus: float,
    D_Neg: float,
  ) -> None:
    super().__init__(usage, geoSource)
    self.K0 = K0
    self.as_Plus = as_Plus
    self.as_Neg = as_Neg
    self.My_Plus = My_Plus
    self.My_Neg = My_Neg
    self.Lamda_S = Lamda_S
    self.Lamda_C = Lamda_C
    self.Lamda_A = Lamda_A
    self.Lamda_K = Lamda_K
    self.c_S = c_S
    self.c_C = c_C
    self.c_A = c_A
    self.c_K = c_K
    self.theta_p_Plus = theta_p_Plus
    self.theta_p_Neg = theta_p_Neg
    self.theta_pc_Plus = theta_pc_Plus
    self.theta_pc_Neg = theta_pc_Neg
    self.Res_Pos = Res_Pos
    self.Res_Neg = Res_Neg
    self.theta_u_Plus = theta_u_Plus
    self.theta_u_Neg = theta_u_Neg
    self.D_Plus = D_Plus
    self.D_Neg = D_Neg

  @classmethod
  def className(cls) -> str:
    return "ModIMKPeakOriented"

  def create(self) -> int:
    OpenSeesXpy._uniaxial_material_raw(
      "ModIMKPeakOriented",
      self.tag,
      self.K0,
      self.as_Plus,
      self.as_Neg,
      self.My_Plus,
      self.My_Neg,
      self.Lamda_S,
      self.Lamda_C,
      self.Lamda_A,
      self.Lamda_K,
      self.c_S,
      self.c_C,
      self.c_A,
      self.c_K,
      self.theta_p_Plus,
      self.theta_p_Neg,
      self.theta_pc_Plus,
      self.theta_pc_Neg,
      self.Res_Pos,
      self.Res_Neg,
      self.theta_u_Plus,
      self.theta_u_Neg,
      self.D_Plus,
      self.D_Neg,
    )
    return self.tag

  @classmethod
  def from_mat_args(
    cls,
    usage: MatUsage,
    geoSource: GeoObject,
    mat_args: Sequence[Any],
  ) -> ModIMKPeakOrientedMat:
    keys = (
      "K0", "as_Plus", "as_Neg", "My_Plus", "My_Neg",
      "Lamda_S", "Lamda_C", "Lamda_A", "Lamda_K",
      "c_S", "c_C", "c_A", "c_K",
      "theta_p_Plus", "theta_p_Neg", "theta_pc_Plus", "theta_pc_Neg",
      "Res_Pos", "Res_Neg", "theta_u_Plus", "theta_u_Neg",
      "D_Plus", "D_Neg",
    )
    return cls(usage=usage, geoSource=geoSource, **dict(zip(keys, [float(v) for v in mat_args])))
