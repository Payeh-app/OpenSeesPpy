[English](README.md)

# OpenSeesPpy

**OpenSeesPpy** بسته رسمی پایتون، لایه دستورات تایپ‌شده و کتابخانه شیءگرای مدلسازی اجزای محدود و سازه‌ای برای موتور **[OpenSeesP](https://github.com/Payeh-app/OpenSeesP)** است که برای گردش‌کارهای برنامه‌نویسی پایتون و تحلیل لرزه‌ای مبتنی بر عملکرد طراحی شده است.

---

## ویژگی‌های کلیدی و معماری لایه‌بندی‌شده

1. **بارگذار بومی چندسکویی (`_binary.py`)**:
   - افزونه کامپایل‌شده `C++` متناظر با مفسر فعال پایتون (`3.12` تا `3.14`، ۶۴ بیتی) را به‌طور خودکار شناسایی و بارگذاری می‌کند:
     - **ویندوز x64**: `src/OpenSeesPpy/OpenSeesP_312.pyd`، `OpenSeesP_313.pyd`، `OpenSeesP_314.pyd`
     - **لینوکس x86_64**: `src/OpenSeesPpy/OpenSeesP_312.cpython-312-x86_64-linux-gnu.so`، `313`، `314`
   - از متغیر محیطی `OPENSEESHPY_PREBUILT` برای بارگذاری از مسیر دلخواه پشتیبانی می‌کند.
2. **لایه هسته و مدل ایزوله (`OpenSeesPpy.py`، `common.py`)**:
   - رابط `OpenSeesPpy` (`opp`) در سطح ماژول به‌همراه کلاس قابل نمونه‌سازی و ایزوله `Model()` (اجرای هم‌زمان چند مدل مستقل در یک فرایند پایتون).
   - ثبت خودکار اسکریپت دستورات (`cmndsLog` با `LogType.File`، `LogType.Stdout` و غیره) برای تولید اسکریپت پایتون مستقل و بازتولیدپذیر.
   - عیب‌یابی ساخت‌یافته `JSON` از طریق `OpenSeesMessageTracker`، `getParsedMessages()`، `getLastError()`، `getLastMessage()` و `catchMessages()`.
   - شمارنده‌های واحد و جهت (`DirType`، `LengthUnit`، `ForceUnit`، `Units`، `UnitsItem`).
3. **لایه دستورات تایپ‌شده و تکمیل خودکار (`OpenSeesXpy.py`، `commands/`)**:
   - زیرفضاهای تایپ‌شده (`OpenSeesXpy.uniaxialMaterial`، `nDMaterial`، `section`، `beamIntegration`، `geomTransf`، `element`، `timeSeries`، `pattern`، `load`، `recorder`، `frictionModel`، `block`) با پشتیبانی کامل از تکمیل خودکار (`autofill`) و راهنمای پارامترها در محیط توسعه.
   - شامل `generalizedimk_args.py` برای ساخت و اعتبارسنجی آرگومان‌های `GeneralizedIMK`.
4. **لایه مدلسازی شیءگرای سازه‌ای (`opx/`)**:
   - گراف کامل شیءگرای اجزای محدود و هندسه (`opx.feModel`، `opx.geoModel`، `opx.geo`، `opx.bim`، `opx.nodes`، `opx.elements`، `opx.materials`، `opx.sections`، `opx.recorders`، `opx.analysis` و غیره) با نوع‌دهی کامل برای محیط توسعه.

---

## روش‌های مختلف فراخوانی دستورات

بسته `OpenSeesPpy` از چهار سبک فراخوانی مکمل پشتیبانی می‌کند:

1. **فراخوانی مستقیم `OpenSeesPpy` (`opp`)**: فراخوانی رویه‌ای سازگار با OpenSeesPy همراه با قابلیت ثبت اسکریپت `cmndsLog`.
2. **نمونه‌های ایزوله `Model()`**: ایزوله‌سازی کامل وضعیت هر مدل (`m1 = Model()`, `m2 = Model()`) برای نشست‌های هم‌زمان.
3. **سازنده‌های تایپ‌شده `OpenSeesXpy`**: فراخوانی با تکمیل خودکار و بررسی امضای پارامترها (`OpenSeesXpy.uniaxialMaterial.GeneralizedIMK(...)`، `OpenSeesXpy.element.zeroLength(...)`).
4. **گراف شیءگرای `opx`**: مدلسازی سطح بالا با موجودیت‌های سازه‌ای (`opx.feModel`، `opx.nodes`، `opx.elements`، `opx.analysis`).

---

## نصب

### از فایل Wheel آماده (پیشنهادی)
```bash
pip install openseesppy-0.1.7-cp312-cp312-win_amd64.whl
```

### ساخت Wheel از کد منبع
اطمینان حاصل کنید که فایل `OpenSeesP_312.pyd` (ساخته‌شده از `OpenSeesP`) در مسیر `src/OpenSeesPpy/` قرار دارد، سپس اجرا کنید:
```bash
python scripts/build_wheel.py
```

---

## شروع سریع

```python
from OpenSeesPpy import DirType, Model, OpenSeesPpy as opp

# ۱. فراخوانی رویه‌ای OpenSeesPpy (opp)
opp.model("Basic", "-ndm", 3, "-ndf", 6)
opp.upDir(DirType.Z)
opp.node(1, 0.0, 0.0, 0.0)
opp.fix(1, 1, 1, 1, 1, 1, 1)

# ۲. نمونه ایزوله Model()
m = Model()
m.model("Basic", "-ndm", 2, "-ndf", 3)
m.node(1, 0.0, 0.0)
print("Isolated model nodes:", m.getNodeTags())
```

---

## فهرست مستندات

- **[راهنمای ویژگی‌ها، لایه‌بندی دسترسی و تکمیل خودکار](docs/features-and-guide.fa.md)** ([English](docs/features-and-guide.md)) — راهنمای تفصیلی کلاس‌های پایتون، لایه‌بندی دسترسی، قابلیت‌های `autofill` و هر چهار روش فراخوانی دستورات.
- **[مخزن موتور تحلیلی OpenSeesP](https://github.com/Payeh-app/OpenSeesP)** — موتور اجزای محدود `C++`، راهنمای بیلد و بنچمارک‌ها.

## مجوز

مجوز MIT — فایل [LICENSE](LICENSE) را ببینید.
