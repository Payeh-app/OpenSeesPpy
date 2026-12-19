[فارسی](features-and-guide.fa.md) | [README](../README.md)

# OpenSeesPpy — Python Classes, Layered Access & Autofill Guide

This document details the layered Python architecture of **`OpenSeesPpy`**, its IDE autofill/type-hinting capabilities, and the four supported ways to invoke `OpenSeesP` commands.

---

## 1. Layered Access Architecture

| Layer | Module / Package | Responsibility |
| :--- | :--- | :--- |
| **Layer 0: Binary Loader** | `_binary.py` | Detects 64-bit Windows/Linux and Python `3.12`–`3.14`, loads `OpenSeesP_3xx.pyd` / `.so` from `src/OpenSeesPpy/` (or `OPENSEESHPY_PREBUILT`). |
| **Layer 1: Core & Diagnostics** | `OpenSeesPpy.py`, `common.py` | Exposes `OpenSeesPpy` (`opp`), `Model`, `OpenSeesMessageTracker`, `LogType`, `DirType`, `UnitsItem`, and `cmndsLog` script recording. |
| **Layer 2: Typed Command Builders** | `OpenSeesXpy.py`, `commands/*.py`, `generalizedimk_args.py` | Exposes strongly-typed command namespaces (`OpenSeesXpy.<category>.<Type>(...)`) with full parameter signatures and docstrings for IDE autofill. |
| **Layer 3: Object-Oriented Graph** | `opx/*.py`, `opx/types/vector.py` | Exposes high-level OO structural entities (`feModel`, `geoModel`, `geo`, `bim`, `nodes`, `elements`, `materials`, `sections`, `recorders`, `analysis`). |

---

## 2. IDE Autofill & Type-Hinting Capabilities

Upstream `OpenSeesPy` exposes flat, untyped `*args` functions, giving IDEs no parameter names, types, or option hints. `OpenSeesPpy` solves this at two levels:

- **`OpenSeesXpy` Typed Namespaces (`commands/`)**:
  - `OpenSeesXpy` binds 12 typed sub-namespaces (`uniaxialMaterial`, `nDMaterial`, `section`, `beamIntegration`, `geomTransf`, `element`, `timeSeries`, `pattern`, `load`, `recorder`, `frictionModel`, `block`).
  - Typing `OpenSeesXpy.uniaxialMaterial.` or `OpenSeesXpy.element.` in VS Code / PyCharm triggers full autocomplete of every supported material/element name, its exact positional/keyword parameters, and inline docstrings.
  - `generalizedimk_args.py` provides structured argument builders and validation for `GeneralizedIMK`.
- **`opx` Object-Oriented Entities (`opx/`)**:
  - Structural components (`opx.nodes`, `opx.elements`, `opx.uniaxialMaterials`, `opx.sections`, `opx.recorders`, `opx.analysis`, etc.) expose typed attributes, constructors, and `opx.types.vector` helpers with full static type-checker support.

---

## 3. Four Ways to Invoke Commands

### 3.1 Direct Procedural `OpenSeesPpy` (`opp`)
Drop-in compatible with classic OpenSeesPy scripts while adding `cmndsLog` recording and `DirType`/`UnitsItem` helpers:
```python
from OpenSeesPpy import DirType, OpenSeesPpy as opp

opp.model("Basic", "-ndm", 2, "-ndf", 3)
opp.upDir(DirType.Y)
opp.node(1, 0.0, 0.0)
opp.uniaxialMaterial("Elastic", 1, 2.0e5)
```

### 3.2 Isolated `Model()` Instances
Create multiple independent FE models in a single Python process without global state collisions:
```python
from OpenSeesPpy import Model

m1 = Model()
m2 = Model()
m1.model("Basic", "-ndm", 2, "-ndf", 3)
m2.model("Basic", "-ndm", 2, "-ndf", 3)
m1.node(1, 0.0, 0.0)
print(m1.getNodeTags(), m2.getNodeTags())  # [1] []
```

### 3.3 Typed `OpenSeesXpy` Builders (Autofill-Enabled)
Use typed sub-namespaces for IDE autocomplete and structured parameter validation:
```python
from OpenSeesPpy import OpenSeesXpy as opx_cmd

opx_cmd.uniaxialMaterial.Elastic(1, 2.0e5)
```

### 3.4 Object-Oriented `opx` Structural Modeling
Build models as typed Python object graphs via `opx` (`feModel`, `nodes`, `elements`, `materials`, `analysis`, `recorders`):
```python
from OpenSeesPpy import opx

# Access OO modeling classes directly from opx
print(dir(opx))
```

---

## 4. Diagnostics & Script Logging

- **JSON Diagnostics (`OpenSeesMessageTracker`)**: Use `opp.getParsedMessages()`, `opp.getLastError()`, `opp.getLastMessage()`, and `with opp.catchMessages() as tracker:` to inspect structured `OpsMessage` JSON events.
- **Reproducible Script Logging (`LogType`)**: Configure `cmndsLog` via `LogType` to emit standalone Python scripts from any `OpenSeesPpy` or `OpenSeesXpy` run.
