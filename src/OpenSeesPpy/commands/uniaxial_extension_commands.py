# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/commands/uniaxial_extension_commands.py.md
"""OpenSeesPpy extension uniaxialMaterial commands (not in OpenSeesPy catalog)."""

from __future__ import annotations

from typing import Any, Sequence

from ..generalizedimk_args import build_generalizedimk_command_args


class _UniaxialMaterialExtensionCommands:
  def __init__(self, owner: Any) -> None:
    self._owner = owner

  def ConfinedConcrete(
    self,
    tag: int,
    fc0: float,
    epsc0: float,
    fcu: float,
    Lambda: float,
    ft: float,
    Ets: float,
    *section_args: Any,
  ) -> Any:
    """
    OpenSeesPpy extension — confined concrete (Mander-style).

    Syntax::

      uniaxialMaterial ConfinedConcrete tag fc0 epsc0 fcu Lambda ft Ets
          [-beam StressUnitToGPa]
          [-column B H cover fyh nBarTop dBarTop nBarBot dBarBot nBarInt dBarInt
                     nBarTransH nBarTransB dBarTrans sStirrup
                     [wrapArea wrapFy wrapSpacing]]

    Note: wrap is three optional trailing doubles (no ``-wrap`` token), matching
    ``OPS_ConfinedConcrete`` in OpenSeesP.
    """
    args: list[Any] = [fc0, epsc0, fcu, Lambda, ft, Ets, *section_args]
    return self._owner._uniaxial_material_raw("ConfinedConcrete", tag, *args)

  def GeneralizedIMK(
    self,
    tag: int,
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
  ) -> Any:
    """
    OpenSeesPpy extension — GeneralizedIMK hysteretic material.

    Args:
      tag: material tag
      posBackBone: positive backbone deformation/force pairs
      negBackBone: optional negative backbone deformation/force pairs
      posGap: optional positive gap (>= 0.0)
      negGap: optional negative gap (<= 0.0, requires negBackBone)
      sigInit: optional initial stress
      gamaS: optional strength deterioration rate
      cS: optional strength deterioration reference
      gamaK: optional stiffness deterioration rate
      cK: optional stiffness deterioration reference
      r0: optional transition parameter (requires r1 and r2)
      r1: optional transition parameter
      r2: optional transition parameter
      rate: optional 5 or 6 rate parameters (eta0, cVisc, LambdaRate, alphaRate, vQs[, tRef])
      posCyclic: optional tokens after ``-posCyclic`` (e.g. ``-peakOriented``)
      negCyclic: optional tokens after ``-negCyclic``
      printFailure: optional ``-printFailure`` flag value
    """
    args = build_generalizedimk_command_args(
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
      printFailure=printFailure,
    )
    return self._owner._uniaxial_material_raw("GeneralizedIMK", tag, *args)

  def Steel05(
    self,
    tag: int,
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
    *extra: Any,
  ) -> Any:
    raise ValueError("uniaxialMaterial Steel05 is removed; use GeneralizedIMK instead")
