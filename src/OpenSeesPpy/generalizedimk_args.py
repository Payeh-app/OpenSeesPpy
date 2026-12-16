# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/generalizedimk_args.py.md
"""Shared GeneralizedIMK token list builder/parser for commands and opx."""

from __future__ import annotations

import math
from typing import Any, Sequence

ALLOWED_FLAGS = frozenset({
  "-posBackBone",
  "-negBackBone",
  "-gap",
  "-sigInit",
  "-deterioration",
  "-rate",
  "-transition",
  "-posCyclic",
  "-negCyclic",
  "-printFailure",
})


def validate_generalizedimk_params(
  posBackBone: Sequence[float] | None,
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
) -> None:
  for name, backbone in (("posBackBone", posBackBone), ("negBackBone", negBackBone)):
    if backbone is None:
      if name == "posBackBone":
        raise ValueError("GeneralizedIMK requires posBackBone")
      continue
    if len(backbone) < 4 or len(backbone) % 2 != 0:
      raise ValueError(f"GeneralizedIMK {name} requires at least 2 (d, f) pairs")
    for val in backbone:
      if not math.isfinite(float(val)):
        raise ValueError(f"GeneralizedIMK {name} values must be finite")

  if posGap is not None:
    pos_gap_f = float(posGap)
    if not math.isfinite(pos_gap_f) or pos_gap_f < 0.0:
      raise ValueError("GeneralizedIMK posGap must be finite and >= 0.0")

  if negGap is not None:
    if negBackBone is None:
      raise ValueError("GeneralizedIMK negGap requires negBackBone")
    neg_gap_f = float(negGap)
    if not math.isfinite(neg_gap_f) or neg_gap_f > 0.0:
      raise ValueError("GeneralizedIMK negGap must be finite and <= 0.0")

  if sigInit is not None and not math.isfinite(float(sigInit)):
    raise ValueError("GeneralizedIMK sigInit must be finite")

  det_vals = (gamaS, cS, gamaK, cK)
  if any(v is not None for v in det_vals):
    if any(v is None for v in det_vals):
      raise ValueError("GeneralizedIMK deterioration requires gamaS, cS, gamaK, and cK")
    for v in det_vals:
      if not math.isfinite(float(v)):  # type: ignore[arg-type]
        raise ValueError("GeneralizedIMK deterioration values must be finite")

  trans_vals = (r0, r1, r2)
  if any(v is not None for v in trans_vals):
    if any(v is None for v in trans_vals):
      raise ValueError("GeneralizedIMK transition requires r0, r1, and r2")
    for v in trans_vals:
      if not math.isfinite(float(v)):  # type: ignore[arg-type]
        raise ValueError("GeneralizedIMK transition values must be finite")

  if posCyclic is not None and len(posCyclic) == 0:
    raise ValueError("GeneralizedIMK posCyclic must be non-empty when provided")
  if negCyclic is not None and len(negCyclic) == 0:
    raise ValueError("GeneralizedIMK negCyclic must be non-empty when provided")

  if rate is not None:
    if len(rate) not in (5, 6):
      raise ValueError("GeneralizedIMK rate requires 5 or 6 values: eta0, cVisc, LambdaRate, alphaRate, vQs[, tRef]")
    rate_floats = [float(v) for v in rate]
    for v in rate_floats:
      if not math.isfinite(v):
        raise ValueError("GeneralizedIMK rate values must be finite")
    eta0, c_visc, lambda_rate, alpha_rate, v_qs = rate_floats[:5]
    if eta0 < 0.0 or c_visc < 0.0 or lambda_rate < 0.0 or v_qs < 0.0:
      raise ValueError("GeneralizedIMK rate eta0, cVisc, LambdaRate, and vQs must be non-negative")
    if (eta0 > 0.0 or lambda_rate > 0.0) and v_qs <= 0.0:
      raise ValueError("GeneralizedIMK rate vQs must be > 0 when eta0 > 0 or LambdaRate > 0")
    if lambda_rate > 0.0:
      if alpha_rate <= 1.0:
        raise ValueError("GeneralizedIMK rate alphaRate must be > 1.0 when LambdaRate > 0")
    elif alpha_rate <= 0.0:
      raise ValueError("GeneralizedIMK rate alphaRate must be > 0.0")
    if len(rate_floats) == 6 and rate_floats[5] <= 0.0:
      raise ValueError("GeneralizedIMK rate tRef must be > 0.0")


def build_generalizedimk_command_args(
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
) -> list[Any]:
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
  args: list[Any] = ["-posBackBone", *posBackBone]
  if posGap is not None:
    args.extend(["-gap", posGap])
  if negBackBone is not None:
    args.extend(["-negBackBone", *negBackBone])
    if negGap is not None:
      args.extend(["-gap", negGap])
  if sigInit is not None:
    args.extend(["-sigInit", sigInit])
  if gamaS is not None:
    args.extend(["-deterioration", gamaS, cS, gamaK, cK])
  if r0 is not None:
    args.extend(["-transition", r0, r1, r2])
  if rate is not None:
    args.extend(["-rate", *rate])
  if posCyclic is not None:
    args.extend(["-posCyclic", *posCyclic])
  if negCyclic is not None:
    args.extend(["-negCyclic", *negCyclic])
  if printFailure is not None:
    args.extend(["-printFailure", printFailure])
  return args


def parse_generalizedimk_mat_args(mat_args: Sequence[Any]) -> dict[str, Any]:
  tokens = list(mat_args)
  pos_backbone: list[float] | None = None
  neg_backbone: list[float] | None = None
  pos_gap: float | None = None
  neg_gap: float | None = None
  sig_init: float | None = None
  gama_s: float | None = None
  c_s: float | None = None
  gama_k: float | None = None
  c_k: float | None = None
  r0: float | None = None
  r1: float | None = None
  r2: float | None = None
  rate: list[float] | None = None
  pos_cyclic: list[str | float] | None = None
  neg_cyclic: list[str | float] | None = None
  print_failure: int | None = None
  index = 0
  last_backbone: str | None = None

  while index < len(tokens):
    flag = tokens[index]
    index += 1
    vals: list[Any] = []
    while index < len(tokens) and tokens[index] not in ALLOWED_FLAGS:
      vals.append(tokens[index])
      index += 1
    if flag == "-posBackBone":
      pos_backbone = [float(value) for value in vals]
      last_backbone = "pos"
    elif flag == "-negBackBone":
      neg_backbone = [float(value) for value in vals]
      last_backbone = "neg"
    elif flag == "-gap":
      if len(vals) != 1:
        raise ValueError("GeneralizedIMK -gap requires one value")
      if last_backbone == "pos":
        pos_gap = float(vals[0])
      elif last_backbone == "neg":
        neg_gap = float(vals[0])
      else:
        raise ValueError("GeneralizedIMK -gap must immediately follow -posBackBone or -negBackBone")
      last_backbone = None
    elif flag == "-sigInit":
      last_backbone = None
      if len(vals) != 1:
        raise ValueError("GeneralizedIMK -sigInit requires one value")
      sig_init = float(vals[0])
    elif flag == "-deterioration":
      last_backbone = None
      if len(vals) != 4:
        raise ValueError("GeneralizedIMK -deterioration requires four values")
      gama_s, c_s, gama_k, c_k = (float(value) for value in vals)
    elif flag == "-transition":
      last_backbone = None
      if len(vals) != 3:
        raise ValueError("GeneralizedIMK -transition requires three values")
      r0, r1, r2 = (float(value) for value in vals)
    elif flag == "-rate":
      last_backbone = None
      rate = [float(value) for value in vals]
    elif flag == "-posCyclic":
      last_backbone = None
      pos_cyclic = vals
    elif flag == "-negCyclic":
      last_backbone = None
      neg_cyclic = vals
    elif flag == "-printFailure":
      last_backbone = None
      if len(vals) != 1:
        raise ValueError("GeneralizedIMK -printFailure requires one value")
      print_failure = int(vals[0])
    else:
      raise ValueError(f"Unknown GeneralizedIMK token: {flag!r}")

  validate_generalizedimk_params(
    pos_backbone,
    neg_backbone,
    posGap=pos_gap,
    negGap=neg_gap,
    sigInit=sig_init,
    gamaS=gama_s,
    cS=c_s,
    gamaK=gama_k,
    cK=c_k,
    r0=r0,
    r1=r1,
    r2=r2,
    rate=rate,
    posCyclic=pos_cyclic,
    negCyclic=neg_cyclic,
  )

  return {
    "posBackBone": pos_backbone,
    "negBackBone": neg_backbone,
    "posGap": pos_gap,
    "negGap": neg_gap,
    "sigInit": sig_init,
    "gamaS": gama_s,
    "cS": c_s,
    "gamaK": gama_k,
    "cK": c_k,
    "r0": r0,
    "r1": r1,
    "r2": r2,
    "rate": rate,
    "posCyclic": pos_cyclic,
    "negCyclic": neg_cyclic,
    "printFailure": print_failure,
  }
