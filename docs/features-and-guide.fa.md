[English](features-and-guide.md) | [معرفی اصلی](../README.fa.md)

# OpenSeesPpy — راهنمای کلاس‌های پایتون، لایه‌بندی دسترسی و تکمیل خودکار

این سند معماری لایه‌بندی‌شده پایتون در بسته **`OpenSeesPpy`**، قابلیت‌های تکمیل خودکار (`autofill`) در محیط توسعه و چهار روش پشتیبانی‌شده برای فراخوانی دستورات `OpenSeesP` را تشریح می‌کند.

---

## ۱. معماری لایه‌بندی‌شده دسترسی

| لایه | ماژول / بسته | مسئولیت |
| :--- | :--- | :--- |
| **لایه ۰: بارگذار باینری** | `_binary.py` | تشخیص ویندوز/لینوکس ۶۴ بیتی و پایتون `3.12` تا `3.14` و بارگذاری `OpenSeesP_3xx.pyd` / `.so` از `src/OpenSeesPpy/` (یا `OPENSEESHPY_PREBUILT`). |
| **لایه ۱: هسته و عیب‌یابی** | `OpenSeesPpy.py`، `common.py` | ارائه `OpenSeesPpy` (`opp`)، `Model`، `OpenSeesMessageTracker`، `LogType`، `DirType`، `UnitsItem` و ثبت اسکریپت `cmndsLog`. |
| **لایه ۲: سازنده‌های تایپ‌شده** | `OpenSeesXpy.py`، `commands/*.py`، `generalizedimk_args.py` | ارائه زیرفضاهای تایپ‌شده (`OpenSeesXpy.<category>.<Type>(...)`) با امضای کامل پارامترها و راهنمای `autofill` در محیط توسعه. |
| **لایه ۳: گراف شیءگرا** | `opx/*.py`، `opx/types/vector.py` | ارائه موجودیت‌های سطح بالای سازه‌ای (`feModel`، `geoModel`، `geo`، `bim`، `nodes`، `elements`، `materials`، `sections`، `recorders`، `analysis`). |

---

## ۲. قابلیت‌های تکمیل خودکار (`autofill`) و نوع‌دهی

نسخه مرجع `OpenSeesPy` توابع تخت و بدون نوع (`*args`) ارائه می‌دهد و محیط توسعه هیچ راهنمایی درباره نام یا نوع پارامترها ندارد. بسته `OpenSeesPpy` این خلأ را در دو سطح برطرف می‌کند:

- **زیرفضاهای تایپ‌شده `OpenSeesXpy` (`commands/`)**:
  - کلاس `OpenSeesXpy` شامل ۱۲ زیرفضای تایپ‌شده (`uniaxialMaterial`، `nDMaterial`، `section`، `beamIntegration`، `geomTransf`، `element`، `timeSeries`، `pattern`، `load`، `recorder`، `frictionModel`، `block`) است.
  - با تایپ `OpenSeesXpy.uniaxialMaterial.` یا `OpenSeesXpy.element.` در محیط‌های توسعه، فهرست کامل مصالح/المان‌ها، پارامترهای دقیق و مستندات داخلی به‌صورت خودکار نمایش داده می‌شوند.
  - ماژول `generalizedimk_args.py` ساخت و اعتبارسنجی ساختاریافته آرگومان‌های `GeneralizedIMK` را فراهم می‌کند.
- **موجودیت‌های شیءگرای `opx` (`opx/`)**:
  - اجزای سازه‌ای (`opx.nodes`، `opx.elements`، `opx.uniaxialMaterials`، `opx.sections`، `opx.recorders`، `opx.analysis` و غیره) دارای ویژگی‌ها و سازنده‌های تایپ‌شده به‌همراه ابزارهای `opx.types.vector` هستند.

---

## ۳. چهار روش فراخوانی دستورات

### ۳.۱ فراخوانی مستقیم و رویه‌ای `OpenSeesPpy` (`opp`)
سازگار با اسکریپت‌های متداول OpenSeesPy همراه با قابلیت ثبت `cmndsLog` و ابزارهای `DirType`/`UnitsItem`:
```python
from OpenSeesPpy import DirType, OpenSeesPpy as opp

opp.model("Basic", "-ndm", 2, "-ndf", 3)
opp.upDir(DirType.Y)
opp.node(1, 0.0, 0.0)
opp.uniaxialMaterial("Elastic", 1, 2.0e5)
```

### ۳.۲ نمونه‌های ایزوله `Model()`
ایجاد چند مدل اجزای محدود کاملاً مستقل در یک فرایند پایتون بدون تداخل وضعیت سراسری:
```python
from OpenSeesPpy import Model

m1 = Model()
m2 = Model()
m1.model("Basic", "-ndm", 2, "-ndf", 3)
m2.model("Basic", "-ndm", 2, "-ndf", 3)
m1.node(1, 0.0, 0.0)
print(m1.getNodeTags(), m2.getNodeTags())  # [1] []
```

### ۳.۳ سازنده‌های تایپ‌شده `OpenSeesXpy` (دارای `autofill`)
استفاده از زیرفضاهای تایپ‌شده برای تکمیل خودکار و اعتبارسنجی پارامترها:
```python
from OpenSeesPpy import OpenSeesXpy as opx_cmd

opx_cmd.uniaxialMaterial.Elastic(1, 2.0e5)
```

### ۳.۴ مدلسازی شیءگرای سازه‌ای `opx`
ساخت مدل‌ها به‌صورت گراف اشیای تایپ‌شده پایتون از طریق `opx` (`feModel`، `nodes`، `elements`، `materials`، `analysis`، `recorders`):
```python
from OpenSeesPpy import opx

# دسترسی مستقیم به کلاس‌های مدلسازی شیءگرا از opx
print(dir(opx))
```

---

## ۴. عیب‌یابی و ثبت اسکریپت دستورات

- **عیب‌یابی `JSON` (`OpenSeesMessageTracker`)**: از `opp.getParsedMessages()`، `opp.getLastError()`، `opp.getLastMessage()` و مدیر زمینه `with opp.catchMessages() as tracker:` برای بررسی پیام‌های ساخت‌یافته `OpsMessage` استفاده کنید.
- **ثبت اسکریپت بازتولیدپذیر (`LogType`)**: با پیکربندی `cmndsLog` از طریق `LogType` می‌توانید اسکریپت پایتون مستقل از هر اجرای `OpenSeesPpy` یا `OpenSeesXpy` تولید کنید.
