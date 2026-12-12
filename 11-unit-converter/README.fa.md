# مبدل واحدها با Kotlin

ابزار خط فرمان برای تبدیل طول (m، km، cm، mm)، جرم (kg، g، lb) و دما (C، F، K). تبدیل بین گروه‌های ناسازگار با پیام خطا رد می‌شود.

## پیش‌نیاز
کامپایلر یا اجراکننده خط فرمان Kotlin و JDK نسخه ۱۷ یا جدیدتر.

## اجرا
```powershell
kotlin Main.kt 12 km m
kotlin Main.kt 25 c f
kotlin Main.kt 2 kg lb
```

## تست‌ها
```powershell
kotlin Main.kt --test
```
