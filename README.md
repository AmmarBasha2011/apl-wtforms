Last updated: 2026-12-01

# مكتبة wtforms للغة APL

نماذج الويب. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wtforms`.

## التثبيت

```
عمار مكتبة تحميل wtforms
```

أو من داخل مشروعك:

```apl
استورد wtforms
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wtforms`، فلازم تكون متسطبة:

```
pip install wtforms
```

## الكلمات اللي بتضيفها

**199 عنصراً عربياً** (الدوال: 198، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دبليو_تي_فورمز_تعريب_افتراضي_ترانسلاتيونس` | `wtforms.i18n.DefaultTranslations` | دالة |
| `دبليو_تي_فورمز_تعريب_افتراضي_ترانسلاتيونس_جيتيكست` | `wtforms.i18n.DefaultTranslations.gettext` | دالة |
| `دبليو_تي_فورمز_تعريب_افتراضي_ترانسلاتيونس_نجيتيكست` | `wtforms.i18n.DefaultTranslations.ngettext` | دالة |
| `دبليو_تي_فورمز_تعريب_جلب_بويلتين_جنو_ترانسلاتيونس` | `wtforms.i18n.get_builtin_gnu_translations` | دالة |
| `دبليو_تي_فورمز_تعريب_جلب_ترانسلاتيونس` | `wtforms.i18n.get_translations` | دالة |
| `دبليو_تي_فورمز_تعريب_دومي_ترانسلاتيونس` | `wtforms.i18n.DummyTranslations` | دالة |
| `دبليو_تي_فورمز_تعريب_دومي_ترانسلاتيونس_جيتيكست` | `wtforms.i18n.DummyTranslations.gettext` | دالة |
| `دبليو_تي_فورمز_تعريب_دومي_ترانسلاتيونس_نجيتيكست` | `wtforms.i18n.DummyTranslations.ngettext` | دالة |
| `دبليو_تي_فورمز_تعريب_ميساجيس_مسار` | `wtforms.i18n.messages_path` | دالة |
| `دبليو_تي_فورمز_داتاليست_بيانات_قائمة` | `wtforms.datalist.DataList` | دالة |
| `دبليو_تي_فورمز_داتاليست_بيانات_قائمة_تشويك` | `wtforms.datalist.DataListChoice` | دالة |
| `دبليو_تي_فورمز_داتاليست_بيانات_قائمة_تشويك_فروم_ينبوت` | `wtforms.datalist.DataListChoice.from_input` | دالة |
| `دبليو_تي_فورمز_داتاليست_بيانات_قائمة_تكرار_تشويسيس` | `wtforms.datalist.DataList.iter_choices` | دالة |
| `دبليو_تي_فورمز_داتاليست_ينوم_داتاليست` | `wtforms.datalist.enum_datalist` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_IP_ادريس` | `wtforms.validators.IPAddress` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_IP_ادريس_تشيك_يبف_4` | `wtforms.validators.IPAddress.check_ipv4` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_IP_ادريس_تشيك_يبف_6` | `wtforms.validators.IPAddress.check_ipv6` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_URL` | `wtforms.validators.URL` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_UUID` | `wtforms.validators.UUID` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_أي_من` | `wtforms.validators.AnyOf` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_أي_من_افتراضي_قيم_فورماتير` | `wtforms.validators.AnyOf.default_values_formatter` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_إيقاف_فاليداتيون` | `wtforms.validators.StopValidation` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_اقرأ_فقط` | `wtforms.validators.ReadOnly` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_بيانات_ريكويريد` | `wtforms.validators.DataRequired` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_تاريخ_مدى` | `wtforms.validators.DateRange` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_ديسابليد` | `wtforms.validators.Disabled` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_رقم_مدى` | `wtforms.validators.NumberRange` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_ريجيكسب` | `wtforms.validators.Regexp` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_طول` | `wtforms.validators.Length` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_فاليداتيون_خطأ` | `wtforms.validators.ValidationError` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_لاشيء_من` | `wtforms.validators.NoneOf` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_لاشيء_من_افتراضي_قيم_فورماتير` | `wtforms.validators.NoneOf.default_values_formatter` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_ماك_ادريس` | `wtforms.validators.MacAddress` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_هوستنام_فاليداتيون` | `wtforms.validators.HostnameValidation` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_وبتيونال` | `wtforms.validators.Optional` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_يكوال_إلى` | `wtforms.validators.EqualTo` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_يميل` | `wtforms.validators.Email` | دالة |
| `دبليو_تي_فورمز_فاليداتورس_ينبوت_ريكويريد` | `wtforms.validators.InputRequired` | دالة |
| `دبليو_تي_فورمز_فورم_أساس_فورم` | `wtforms.form.BaseForm` | دالة |
| `دبليو_تي_فورمز_فورم_أساس_فورم_بروسيس` | `wtforms.form.BaseForm.process` | دالة |
| `دبليو_تي_فورمز_فورم_أساس_فورم_بوبولات_وبج` | `wtforms.form.BaseForm.populate_obj` | دالة |
| `دبليو_تي_فورمز_فورم_أساس_فورم_بوست_بروسيس` | `wtforms.form.BaseForm.post_process` | دالة |
| `دبليو_تي_فورمز_فورم_أساس_فورم_فاليدات` | `wtforms.form.BaseForm.validate` | دالة |
| `دبليو_تي_فورمز_فورم_فورم` | `wtforms.form.Form` | دالة |
| `دبليو_تي_فورمز_فورم_فورم_فاليدات` | `wtforms.form.Form.validate` | دالة |
| `دبليو_تي_فورمز_فورم_فورم_ميتا` | `wtforms.form.FormMeta` | دالة |
| `دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_أسبوع_فيلد` | `wtforms.fields.datetime.WeekField` | دالة |
| `دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_أسبوع_فيلد_بروسيس_فورمداتا` | `wtforms.fields.datetime.WeekField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_تاريخ_فيلد` | `wtforms.fields.datetime.DateField` | دالة |
| `دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_تاريخ_فيلد_بروسيس_فورمداتا` | `wtforms.fields.datetime.DateField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_تاريخ_وقت_فيلد` | `wtforms.fields.datetime.DateTimeField` | دالة |
| `دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_تاريخ_وقت_فيلد_بروسيس_فورمداتا` | `wtforms.fields.datetime.DateTimeField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_تاريخ_وقت_لوكال_فيلد` | `wtforms.fields.datetime.DateTimeLocalField` | دالة |
| `دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_تاريخ_وقت_لوكال_فيلد_بروسيس_فورمداتا` | `wtforms.fields.datetime.DateTimeLocalField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_شهر_فيلد` | `wtforms.fields.datetime.MonthField` | دالة |
| `دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_وقت_فيلد` | `wtforms.fields.datetime.TimeField` | دالة |
| `دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_وقت_فيلد_بروسيس_فورمداتا` | `wtforms.fields.datetime.TimeField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_تشويك` | `wtforms.fields.choices.Choice` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_راديو_فيلد` | `wtforms.fields.choices.RadioField` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_تشويك` | `wtforms.fields.choices.SelectChoice` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_تشويك_فروم_ينبوت` | `wtforms.fields.choices.SelectChoice.from_input` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد` | `wtforms.fields.choices.SelectField` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_أساس` | `wtforms.fields.choices.SelectFieldBase` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_أساس_تكرار_تشويسيس` | `wtforms.fields.choices.SelectFieldBase.iter_choices` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_أساس_تكرار_جراوبس` | `wtforms.fields.choices.SelectFieldBase.iter_groups` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_أساس_يملك_جراوبس` | `wtforms.fields.choices.SelectFieldBase.has_groups` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_بر_فاليدات` | `wtforms.fields.choices.SelectField.pre_validate` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_بروسيس_بيانات` | `wtforms.fields.choices.SelectField.process_data` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_بروسيس_فورمداتا` | `wtforms.fields.choices.SelectField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_بوست_بروسيس` | `wtforms.fields.choices.SelectField.post_process` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_تكرار_تشويسيس` | `wtforms.fields.choices.SelectField.iter_choices` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_تكرار_جراوبس` | `wtforms.fields.choices.SelectField.iter_groups` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_يملك_جراوبس` | `wtforms.fields.choices.SelectField.has_groups` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_مولتيبل_فيلد` | `wtforms.fields.choices.SelectMultipleField` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_مولتيبل_فيلد_بر_فاليدات` | `wtforms.fields.choices.SelectMultipleField.pre_validate` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_مولتيبل_فيلد_بروسيس_بيانات` | `wtforms.fields.choices.SelectMultipleField.process_data` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_مولتيبل_فيلد_بروسيس_فورمداتا` | `wtforms.fields.choices.SelectMultipleField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_مولتيبل_فيلد_تكرار_تشويسيس` | `wtforms.fields.choices.SelectMultipleField.iter_choices` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_مولتيبل_فيلد_تكرار_جراوبس` | `wtforms.fields.choices.SelectMultipleField.iter_groups` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_ينوم_تشويسيس` | `wtforms.fields.choices.enum_choices` | دالة |
| `دبليو_تي_فورمز_فيلدس_تشويسيس_ينوم_كويرك` | `wtforms.fields.choices.enum_coerce` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_URL_فيلد` | `wtforms.fields.simple.URLField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_باسورد_فيلد` | `wtforms.fields.simple.PasswordField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_بوتون_فيلد` | `wtforms.fields.simple.ButtonField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_بوتون_فيلد_بروسيس_بيانات` | `wtforms.fields.simple.ButtonField.process_data` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_بوتون_فيلد_بروسيس_فورمداتا` | `wtforms.fields.simple.ButtonField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_بولين_فيلد` | `wtforms.fields.simple.BooleanField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_بولين_فيلد_بروسيس_بيانات` | `wtforms.fields.simple.BooleanField.process_data` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_بولين_فيلد_بروسيس_فورمداتا` | `wtforms.fields.simple.BooleanField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_تيل_فيلد` | `wtforms.fields.simple.TelField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_سوبميت_فيلد` | `wtforms.fields.simple.SubmitField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_سيرتش_فيلد` | `wtforms.fields.simple.SearchField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_كولور_فيلد` | `wtforms.fields.simple.ColorField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_ملف_فيلد` | `wtforms.fields.simple.FileField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_مولتيبل_ملف_فيلد` | `wtforms.fields.simple.MultipleFileField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_مولتيبل_ملف_فيلد_بروسيس_فورمداتا` | `wtforms.fields.simple.MultipleFileField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_نص_اري_فيلد` | `wtforms.fields.simple.TextAreaField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_نص_فيلد` | `wtforms.fields.simple.StringField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_نص_فيلد_بروسيس_فورمداتا` | `wtforms.fields.simple.StringField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_هيدين_فيلد` | `wtforms.fields.simple.HiddenField` | دالة |
| `دبليو_تي_فورمز_فيلدس_سيمبل_يميل_فيلد` | `wtforms.fields.simple.EmailField` | دالة |
| `دبليو_تي_فورمز_فيلدس_فورم_فورم_فيلد` | `wtforms.fields.form.FormField` | دالة |
| `دبليو_تي_فورمز_فيلدس_فورم_فورم_فيلد_بروسيس` | `wtforms.fields.form.FormField.process` | دالة |
| `دبليو_تي_فورمز_فيلدس_فورم_فورم_فيلد_بوبولات_وبج` | `wtforms.fields.form.FormField.populate_obj` | دالة |
| `دبليو_تي_فورمز_فيلدس_فورم_فورم_فيلد_بوست_بروسيس` | `wtforms.fields.form.FormField.post_process` | دالة |
| `دبليو_تي_فورمز_فيلدس_فورم_فورم_فيلد_فاليدات` | `wtforms.fields.form.FormField.validate` | دالة |
| `دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة` | `wtforms.fields.list.FieldList` | دالة |
| `دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_أدرج_ينتري` | `wtforms.fields.list.FieldList.insert_entry` | دالة |
| `دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_ألحق_ينتري` | `wtforms.fields.list.FieldList.append_entry` | دالة |
| `دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_اسحب_ينتري` | `wtforms.fields.list.FieldList.pop_entry` | دالة |
| `دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_بروسيس` | `wtforms.fields.list.FieldList.process` | دالة |
| `دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_بوبولات_وبج` | `wtforms.fields.list.FieldList.populate_obj` | دالة |
| `دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_بوست_بروسيس` | `wtforms.fields.list.FieldList.post_process` | دالة |
| `دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_فاليدات` | `wtforms.fields.list.FieldList.validate` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_أعلام` | `wtforms.fields.core.Flags` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد` | `wtforms.fields.core.Field` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد_بر_فاليدات` | `wtforms.fields.core.Field.pre_validate` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد_بروسيس` | `wtforms.fields.core.Field.process` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد_بروسيس_بيانات` | `wtforms.fields.core.Field.process_data` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد_بروسيس_فورمداتا` | `wtforms.fields.core.Field.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد_بوبولات_وبج` | `wtforms.fields.core.Field.populate_obj` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد_بوست_بروسيس` | `wtforms.fields.core.Field.post_process` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد_بوست_فاليدات` | `wtforms.fields.core.Field.post_validate` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد_تشيك_فاليداتورس` | `wtforms.fields.core.Field.check_validators` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد_جيتيكست` | `wtforms.fields.core.Field.gettext` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد_داتاليست` | `wtforms.fields.core.Field.datalist` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد_فاليدات` | `wtforms.fields.core.Field.validate` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_فيلد_نجيتيكست` | `wtforms.fields.core.Field.ngettext` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_لابيل` | `wtforms.fields.core.Label` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_ونباوند_فيلد` | `wtforms.fields.core.UnboundField` | دالة |
| `دبليو_تي_فورمز_فيلدس_كور_ونباوند_فيلد_بيند` | `wtforms.fields.core.UnboundField.bind` | دالة |
| `دبليو_تي_فورمز_فيلدس_نوميريك_ديسيمال_فيلد` | `wtforms.fields.numeric.DecimalField` | دالة |
| `دبليو_تي_فورمز_فيلدس_نوميريك_ديسيمال_فيلد_بروسيس_فورمداتا` | `wtforms.fields.numeric.DecimalField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_نوميريك_ديسيمال_مدى_فيلد` | `wtforms.fields.numeric.DecimalRangeField` | دالة |
| `دبليو_تي_فورمز_فيلدس_نوميريك_عشري_فيلد` | `wtforms.fields.numeric.FloatField` | دالة |
| `دبليو_تي_فورمز_فيلدس_نوميريك_عشري_فيلد_بروسيس_فورمداتا` | `wtforms.fields.numeric.FloatField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_نوميريك_لغة_اوار_رقم_فيلد` | `wtforms.fields.numeric.LocaleAwareNumberField` | دالة |
| `دبليو_تي_فورمز_فيلدس_نوميريك_ينتيجير_فيلد` | `wtforms.fields.numeric.IntegerField` | دالة |
| `دبليو_تي_فورمز_فيلدس_نوميريك_ينتيجير_فيلد_بروسيس_بيانات` | `wtforms.fields.numeric.IntegerField.process_data` | دالة |
| `دبليو_تي_فورمز_فيلدس_نوميريك_ينتيجير_فيلد_بروسيس_فورمداتا` | `wtforms.fields.numeric.IntegerField.process_formdata` | دالة |
| `دبليو_تي_فورمز_فيلدس_نوميريك_ينتيجير_مدى_فيلد` | `wtforms.fields.numeric.IntegerRangeField` | دالة |
| `دبليو_تي_فورمز_كسرف_سيسيون_سيسيون_CSRF` | `wtforms.csrf.session.SessionCSRF` | دالة |
| `دبليو_تي_فورمز_كسرف_سيسيون_سيسيون_CSRF_جينيرات_كسرف_توكين` | `wtforms.csrf.session.SessionCSRF.generate_csrf_token` | دالة |
| `دبليو_تي_فورمز_كسرف_سيسيون_سيسيون_CSRF_سيتوب_فورم` | `wtforms.csrf.session.SessionCSRF.setup_form` | دالة |
| `دبليو_تي_فورمز_كسرف_سيسيون_سيسيون_CSRF_فاليدات_كسرف_توكين` | `wtforms.csrf.session.SessionCSRF.validate_csrf_token` | دالة |
| `دبليو_تي_فورمز_كسرف_سيسيون_سيسيون_CSRF_نو` | `wtforms.csrf.session.SessionCSRF.now` | دالة |
| `دبليو_تي_فورمز_كسرف_كور_CSRF` | `wtforms.csrf.core.CSRF` | دالة |
| `دبليو_تي_فورمز_كسرف_كور_CSRF_توكين_فيلد` | `wtforms.csrf.core.CSRFTokenField` | دالة |
| `دبليو_تي_فورمز_كسرف_كور_CSRF_توكين_فيلد_بر_فاليدات` | `wtforms.csrf.core.CSRFTokenField.pre_validate` | دالة |
| `دبليو_تي_فورمز_كسرف_كور_CSRF_توكين_فيلد_بروسيس` | `wtforms.csrf.core.CSRFTokenField.process` | دالة |
| `دبليو_تي_فورمز_كسرف_كور_CSRF_توكين_فيلد_بوبولات_وبج` | `wtforms.csrf.core.CSRFTokenField.populate_obj` | دالة |
| `دبليو_تي_فورمز_كسرف_كور_CSRF_جينيرات_كسرف_توكين` | `wtforms.csrf.core.CSRF.generate_csrf_token` | دالة |
| `دبليو_تي_فورمز_كسرف_كور_CSRF_سيتوب_فورم` | `wtforms.csrf.core.CSRF.setup_form` | دالة |
| `دبليو_تي_فورمز_كسرف_كور_CSRF_فاليدات_كسرف_توكين` | `wtforms.csrf.core.CSRF.validate_csrf_token` | دالة |
| `دبليو_تي_فورمز_ميتا_افتراضي_ميتا` | `wtforms.meta.DefaultMeta` | دالة |
| `دبليو_تي_فورمز_ميتا_افتراضي_ميتا_بويلد_كسرف` | `wtforms.meta.DefaultMeta.build_csrf` | دالة |
| `دبليو_تي_فورمز_ميتا_افتراضي_ميتا_بيند_فيلد` | `wtforms.meta.DefaultMeta.bind_field` | دالة |
| `دبليو_تي_فورمز_ميتا_افتراضي_ميتا_جلب_ترانسلاتيونس` | `wtforms.meta.DefaultMeta.get_translations` | دالة |
| `دبليو_تي_فورمز_ميتا_افتراضي_ميتا_حدّث_قيم` | `wtforms.meta.DefaultMeta.update_values` | دالة |
| `دبليو_تي_فورمز_ميتا_افتراضي_ميتا_ريندير_فيلد` | `wtforms.meta.DefaultMeta.render_field` | دالة |
| `دبليو_تي_فورمز_ميتا_افتراضي_ميتا_وراب_فورمداتا` | `wtforms.meta.DefaultMeta.wrap_formdata` | دالة |
| `دبليو_تي_فورمز_وتيلس_كلين_تاريخ_ووقت_فورمات_فور_ستربتيم` | `wtforms.utils.clean_datetime_format_for_strptime` | دالة |
| `دبليو_تي_فورمز_وتيلس_ونسيت_قيمة` | `wtforms.utils.UnsetValue` | دالة |
| `دبليو_تي_فورمز_وتيلس_ويبوب_ينبوت_غلاف` | `wtforms.utils.WebobInputWrapper` | دالة |
| `دبليو_تي_فورمز_وتيلس_ويبوب_ينبوت_غلاف_جيتليست` | `wtforms.utils.WebobInputWrapper.getlist` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_URL_ينبوت` | `wtforms.widgets.core.URLInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_أسبوع_ينبوت` | `wtforms.widgets.core.WeekInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_باسورد_ينبوت` | `wtforms.widgets.core.PasswordInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_بوتون` | `wtforms.widgets.core.Button` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_بوتون_هتمل_بارامس` | `wtforms.widgets.core.Button.html_params` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_بيانات_قائمة_ويدجيت` | `wtforms.widgets.core.DataListWidget` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_تابل_ويدجيت` | `wtforms.widgets.core.TableWidget` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_تاريخ_وقت_لوكال_ينبوت` | `wtforms.widgets.core.DateTimeLocalInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_تاريخ_وقت_ينبوت` | `wtforms.widgets.core.DateTimeInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_تاريخ_ينبوت` | `wtforms.widgets.core.DateInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_تشيكبوكس_ينبوت` | `wtforms.widgets.core.CheckboxInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_تيل_ينبوت` | `wtforms.widgets.core.TelInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_خيار` | `wtforms.widgets.core.Option` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_راديو_ينبوت` | `wtforms.widgets.core.RadioInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_رقم_ينبوت` | `wtforms.widgets.core.NumberInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_سوبميت_ينبوت` | `wtforms.widgets.core.SubmitInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_سيرتش_ينبوت` | `wtforms.widgets.core.SearchInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_سيليكت` | `wtforms.widgets.core.Select` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_سيليكت_ريندير_خيار` | `wtforms.widgets.core.Select.render_option` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_شهر_ينبوت` | `wtforms.widgets.core.MonthInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_قائمة_ويدجيت` | `wtforms.widgets.core.ListWidget` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_كلين_مفتاح` | `wtforms.widgets.core.clean_key` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_كولور_ينبوت` | `wtforms.widgets.core.ColorInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_مدى_ينبوت` | `wtforms.widgets.core.RangeInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_ملف_ينبوت` | `wtforms.widgets.core.FileInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_نص_اري` | `wtforms.widgets.core.TextArea` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_نص_ينبوت` | `wtforms.widgets.core.TextInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_هتمل_بارامس` | `wtforms.widgets.core.html_params` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_هيدين_ينبوت` | `wtforms.widgets.core.HiddenInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_وقت_ينبوت` | `wtforms.widgets.core.TimeInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_يميل_ينبوت` | `wtforms.widgets.core.EmailInput` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_ينبوت` | `wtforms.widgets.core.Input` | دالة |
| `دبليو_تي_فورمز_ويدجيتس_كور_ينبوت_هتمل_بارامس` | `wtforms.widgets.core.Input.html_params` | دالة |
| `دبليو_تي_فورمز_كسرف_سيسيون_سيسيون_CSRF_TIME_فورمات` | `wtforms.csrf.session.SessionCSRF.TIME_FORMAT` | ثابت |
