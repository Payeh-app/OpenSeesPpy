[فارسی](README.fa.md)

# OpenSeesPpy

**OpenSeesPpy** is the official Python wrapper, typed command-builder layer, and object-oriented finite-element / structural-modeling library for **[OpenSeesP](https://github.com/Payeh-app/OpenSeesP)** — an OpenSees C++ computation engine optimized for programmatic Python workflows and performance-based seismic analysis.

---

## Key Features & Layered Architecture

1. **Cross-Platform Native Binary Loader (`_binary.py`)**:
   - Automatically resolves and loads the compiled `OpenSeesP` C++ extension matching the active Python interpreter (`3.12`–`3.14`, 64-bit):
     - **Windows x64**: `src/OpenSeesPpy/OpenSeesP_312.pyd`, `OpenSeesP_313.pyd`, `OpenSeesP_314.pyd`
     - **Linux x86_64**: `src/OpenSeesPpy/OpenSeesP_312.cpython-312-x86_64-linux-gnu.so`, `313`, `314`
   - Supports `OPENSEESHPY_PREBUILT` directory override for custom or staged builds.
2. **Core Wrapper & Isolated `Model` (`OpenSeesPpy.py`, `common.py`)**:
   - Drop-in `OpenSeesPpy` (`opp`) module-level API plus instantiable isolated `Model()` containers (multiple independent FE models in one Python process).
   - Built-in `cmndsLog` script recording (`LogType.File`, `LogType.Stdout`, etc.) that emits standalone reproducible Python scripts.
   - Structured JSON diagnostics via `OpenSeesMessageTracker`, `getParsedMessages()`, `getLastError()`, `getLastMessage()`, and `catchMessages()`.
   - Unit and coordinate enumerations (`DirType`, `LengthUnit`, `ForceUnit`, `Units`, `UnitsItem`).
3. **Typed Command & Autofill Layer (`OpenSeesXpy.py`, `commands/`)**:
   - Strongly-typed command namespaces (`OpenSeesXpy.uniaxialMaterial`, `nDMaterial`, `section`, `beamIntegration`, `geomTransf`, `element`, `timeSeries`, `pattern`, `load`, `recorder`, `frictionModel`, `block`) with full IDE autocomplete/autofill signatures and parameter docstrings.
   - Includes `generalizedimk_args.py` for structured `GeneralizedIMK` backbone/deterioration/rate argument construction and validation.
4. **Object-Oriented Structural Modeling Layer (`opx/`)**:
   - Full object-oriented FE & geometry graph (`opx.feModel`, `opx.geoModel`, `opx.geo`, `opx.bim`, `opx.nodes`, `opx.elements`, `opx.materials`, `opx.sections`, `opx.recorders`, `opx.analysis`, etc.) with clean IDE type hints and entity-level methods.

---

## Ways to Invoke Commands

`OpenSeesPpy` supports four complementary calling styles depending on your workflow:

1. **Direct `OpenSeesPpy` (`opp`)**: Classic procedural OpenSeesPy-compatible calls with optional `cmndsLog` script recording.
2. **Isolated `Model()` Instances**: Object-oriented per-model isolation (`m1 = Model()`, `m2 = Model()`) for concurrent or multi-model sessions.
3. **Typed `OpenSeesXpy` Builders**: IDE-assisted, signature-checked command namespaces (`OpenSeesXpy.uniaxialMaterial.GeneralizedIMK(...)`, `OpenSeesXpy.element.zeroLength(...)`).
4. **Object-Oriented `opx` Graph**: High-level structural entities (`opx.feModel`, `opx.nodes`, `opx.elements`, `opx.analysis`).

---

## Installation

### From Prebuilt Wheel (Recommended)
```bash
pip install openseesppy-0.1.7-cp312-cp312-win_amd64.whl
```

### Build Wheel from Source
Ensure `OpenSeesP_312.pyd` (built from `OpenSeesP`) is present in `src/OpenSeesPpy/`, then run:
```bash
python scripts/build_wheel.py
```

---

## Quick Start

```python
from OpenSeesPpy import DirType, Model, OpenSeesPpy as opp

# 1. Procedural OpenSeesPpy (opp)
opp.model("Basic", "-ndm", 3, "-ndf", 6)
opp.upDir(DirType.Z)
opp.node(1, 0.0, 0.0, 0.0)
opp.fix(1, 1, 1, 1, 1, 1, 1)

# 2. Isolated Model() instance
m = Model()
m.model("Basic", "-ndm", 2, "-ndf", 3)
m.node(1, 0.0, 0.0)
print("Isolated model nodes:", m.getNodeTags())
```

---

## Documentation Index

- **[Features, Layered Access & Autofill Guide](docs/features-and-guide.md)** ([فارسی](docs/features-and-guide.fa.md)) — Detailed guide to Python classes, layered access, IDE autofill, and all four command-calling styles.
- **[OpenSeesP Engine Repository](https://github.com/Payeh-app/OpenSeesP)** — C++ finite element engine, build instructions, and benchmarks.

## License

MIT License — see [LICENSE](LICENSE).
