"""مولّد تلقائياً — مكتبة wtforms لـ APL.

نماذج الويب.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wtforms، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WTFORMS_FUNCS = {
    "دبليو_تي_فورمز_تعريب_افتراضي_ترانسلاتيونس": "wtforms.i18n.DefaultTranslations",
    "دبليو_تي_فورمز_تعريب_افتراضي_ترانسلاتيونس_جيتيكست": "wtforms.i18n.DefaultTranslations.gettext",
    "دبليو_تي_فورمز_تعريب_افتراضي_ترانسلاتيونس_نجيتيكست": "wtforms.i18n.DefaultTranslations.ngettext",
    "دبليو_تي_فورمز_تعريب_جلب_بويلتين_جنو_ترانسلاتيونس": "wtforms.i18n.get_builtin_gnu_translations",
    "دبليو_تي_فورمز_تعريب_جلب_ترانسلاتيونس": "wtforms.i18n.get_translations",
    "دبليو_تي_فورمز_تعريب_دومي_ترانسلاتيونس": "wtforms.i18n.DummyTranslations",
    "دبليو_تي_فورمز_تعريب_دومي_ترانسلاتيونس_جيتيكست": "wtforms.i18n.DummyTranslations.gettext",
    "دبليو_تي_فورمز_تعريب_دومي_ترانسلاتيونس_نجيتيكست": "wtforms.i18n.DummyTranslations.ngettext",
    "دبليو_تي_فورمز_تعريب_ميساجيس_مسار": "wtforms.i18n.messages_path",
    "دبليو_تي_فورمز_داتاليست_بيانات_قائمة": "wtforms.datalist.DataList",
    "دبليو_تي_فورمز_داتاليست_بيانات_قائمة_تشويك": "wtforms.datalist.DataListChoice",
    "دبليو_تي_فورمز_داتاليست_بيانات_قائمة_تشويك_فروم_ينبوت": "wtforms.datalist.DataListChoice.from_input",
    "دبليو_تي_فورمز_داتاليست_بيانات_قائمة_تكرار_تشويسيس": "wtforms.datalist.DataList.iter_choices",
    "دبليو_تي_فورمز_داتاليست_ينوم_داتاليست": "wtforms.datalist.enum_datalist",
    "دبليو_تي_فورمز_فاليداتورس_IP_ادريس": "wtforms.validators.IPAddress",
    "دبليو_تي_فورمز_فاليداتورس_IP_ادريس_تشيك_يبف_4": "wtforms.validators.IPAddress.check_ipv4",
    "دبليو_تي_فورمز_فاليداتورس_IP_ادريس_تشيك_يبف_6": "wtforms.validators.IPAddress.check_ipv6",
    "دبليو_تي_فورمز_فاليداتورس_URL": "wtforms.validators.URL",
    "دبليو_تي_فورمز_فاليداتورس_UUID": "wtforms.validators.UUID",
    "دبليو_تي_فورمز_فاليداتورس_أي_من": "wtforms.validators.AnyOf",
    "دبليو_تي_فورمز_فاليداتورس_أي_من_افتراضي_قيم_فورماتير": "wtforms.validators.AnyOf.default_values_formatter",
    "دبليو_تي_فورمز_فاليداتورس_إيقاف_فاليداتيون": "wtforms.validators.StopValidation",
    "دبليو_تي_فورمز_فاليداتورس_اقرأ_فقط": "wtforms.validators.ReadOnly",
    "دبليو_تي_فورمز_فاليداتورس_بيانات_ريكويريد": "wtforms.validators.DataRequired",
    "دبليو_تي_فورمز_فاليداتورس_تاريخ_مدى": "wtforms.validators.DateRange",
    "دبليو_تي_فورمز_فاليداتورس_ديسابليد": "wtforms.validators.Disabled",
    "دبليو_تي_فورمز_فاليداتورس_رقم_مدى": "wtforms.validators.NumberRange",
    "دبليو_تي_فورمز_فاليداتورس_ريجيكسب": "wtforms.validators.Regexp",
    "دبليو_تي_فورمز_فاليداتورس_طول": "wtforms.validators.Length",
    "دبليو_تي_فورمز_فاليداتورس_فاليداتيون_خطأ": "wtforms.validators.ValidationError",
    "دبليو_تي_فورمز_فاليداتورس_لاشيء_من": "wtforms.validators.NoneOf",
    "دبليو_تي_فورمز_فاليداتورس_لاشيء_من_افتراضي_قيم_فورماتير": "wtforms.validators.NoneOf.default_values_formatter",
    "دبليو_تي_فورمز_فاليداتورس_ماك_ادريس": "wtforms.validators.MacAddress",
    "دبليو_تي_فورمز_فاليداتورس_هوستنام_فاليداتيون": "wtforms.validators.HostnameValidation",
    "دبليو_تي_فورمز_فاليداتورس_وبتيونال": "wtforms.validators.Optional",
    "دبليو_تي_فورمز_فاليداتورس_يكوال_إلى": "wtforms.validators.EqualTo",
    "دبليو_تي_فورمز_فاليداتورس_يميل": "wtforms.validators.Email",
    "دبليو_تي_فورمز_فاليداتورس_ينبوت_ريكويريد": "wtforms.validators.InputRequired",
    "دبليو_تي_فورمز_فورم_أساس_فورم": "wtforms.form.BaseForm",
    "دبليو_تي_فورمز_فورم_أساس_فورم_بروسيس": "wtforms.form.BaseForm.process",
    "دبليو_تي_فورمز_فورم_أساس_فورم_بوبولات_وبج": "wtforms.form.BaseForm.populate_obj",
    "دبليو_تي_فورمز_فورم_أساس_فورم_بوست_بروسيس": "wtforms.form.BaseForm.post_process",
    "دبليو_تي_فورمز_فورم_أساس_فورم_فاليدات": "wtforms.form.BaseForm.validate",
    "دبليو_تي_فورمز_فورم_فورم": "wtforms.form.Form",
    "دبليو_تي_فورمز_فورم_فورم_فاليدات": "wtforms.form.Form.validate",
    "دبليو_تي_فورمز_فورم_فورم_ميتا": "wtforms.form.FormMeta",
    "دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_أسبوع_فيلد": "wtforms.fields.datetime.WeekField",
    "دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_أسبوع_فيلد_بروسيس_فورمداتا": "wtforms.fields.datetime.WeekField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_تاريخ_فيلد": "wtforms.fields.datetime.DateField",
    "دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_تاريخ_فيلد_بروسيس_فورمداتا": "wtforms.fields.datetime.DateField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_تاريخ_وقت_فيلد": "wtforms.fields.datetime.DateTimeField",
    "دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_تاريخ_وقت_فيلد_بروسيس_فورمداتا": "wtforms.fields.datetime.DateTimeField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_تاريخ_وقت_لوكال_فيلد": "wtforms.fields.datetime.DateTimeLocalField",
    "دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_تاريخ_وقت_لوكال_فيلد_بروسيس_فورمداتا": "wtforms.fields.datetime.DateTimeLocalField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_شهر_فيلد": "wtforms.fields.datetime.MonthField",
    "دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_وقت_فيلد": "wtforms.fields.datetime.TimeField",
    "دبليو_تي_فورمز_فيلدس_تاريخ_ووقت_وقت_فيلد_بروسيس_فورمداتا": "wtforms.fields.datetime.TimeField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_تشويك": "wtforms.fields.choices.Choice",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_راديو_فيلد": "wtforms.fields.choices.RadioField",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_تشويك": "wtforms.fields.choices.SelectChoice",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_تشويك_فروم_ينبوت": "wtforms.fields.choices.SelectChoice.from_input",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد": "wtforms.fields.choices.SelectField",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_أساس": "wtforms.fields.choices.SelectFieldBase",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_أساس_تكرار_تشويسيس": "wtforms.fields.choices.SelectFieldBase.iter_choices",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_أساس_تكرار_جراوبس": "wtforms.fields.choices.SelectFieldBase.iter_groups",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_أساس_يملك_جراوبس": "wtforms.fields.choices.SelectFieldBase.has_groups",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_بر_فاليدات": "wtforms.fields.choices.SelectField.pre_validate",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_بروسيس_بيانات": "wtforms.fields.choices.SelectField.process_data",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_بروسيس_فورمداتا": "wtforms.fields.choices.SelectField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_بوست_بروسيس": "wtforms.fields.choices.SelectField.post_process",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_تكرار_تشويسيس": "wtforms.fields.choices.SelectField.iter_choices",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_تكرار_جراوبس": "wtforms.fields.choices.SelectField.iter_groups",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_فيلد_يملك_جراوبس": "wtforms.fields.choices.SelectField.has_groups",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_مولتيبل_فيلد": "wtforms.fields.choices.SelectMultipleField",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_مولتيبل_فيلد_بر_فاليدات": "wtforms.fields.choices.SelectMultipleField.pre_validate",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_مولتيبل_فيلد_بروسيس_بيانات": "wtforms.fields.choices.SelectMultipleField.process_data",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_مولتيبل_فيلد_بروسيس_فورمداتا": "wtforms.fields.choices.SelectMultipleField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_مولتيبل_فيلد_تكرار_تشويسيس": "wtforms.fields.choices.SelectMultipleField.iter_choices",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_سيليكت_مولتيبل_فيلد_تكرار_جراوبس": "wtforms.fields.choices.SelectMultipleField.iter_groups",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_ينوم_تشويسيس": "wtforms.fields.choices.enum_choices",
    "دبليو_تي_فورمز_فيلدس_تشويسيس_ينوم_كويرك": "wtforms.fields.choices.enum_coerce",
    "دبليو_تي_فورمز_فيلدس_سيمبل_URL_فيلد": "wtforms.fields.simple.URLField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_باسورد_فيلد": "wtforms.fields.simple.PasswordField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_بوتون_فيلد": "wtforms.fields.simple.ButtonField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_بوتون_فيلد_بروسيس_بيانات": "wtforms.fields.simple.ButtonField.process_data",
    "دبليو_تي_فورمز_فيلدس_سيمبل_بوتون_فيلد_بروسيس_فورمداتا": "wtforms.fields.simple.ButtonField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_سيمبل_بولين_فيلد": "wtforms.fields.simple.BooleanField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_بولين_فيلد_بروسيس_بيانات": "wtforms.fields.simple.BooleanField.process_data",
    "دبليو_تي_فورمز_فيلدس_سيمبل_بولين_فيلد_بروسيس_فورمداتا": "wtforms.fields.simple.BooleanField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_سيمبل_تيل_فيلد": "wtforms.fields.simple.TelField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_سوبميت_فيلد": "wtforms.fields.simple.SubmitField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_سيرتش_فيلد": "wtforms.fields.simple.SearchField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_كولور_فيلد": "wtforms.fields.simple.ColorField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_ملف_فيلد": "wtforms.fields.simple.FileField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_مولتيبل_ملف_فيلد": "wtforms.fields.simple.MultipleFileField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_مولتيبل_ملف_فيلد_بروسيس_فورمداتا": "wtforms.fields.simple.MultipleFileField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_سيمبل_نص_اري_فيلد": "wtforms.fields.simple.TextAreaField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_نص_فيلد": "wtforms.fields.simple.StringField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_نص_فيلد_بروسيس_فورمداتا": "wtforms.fields.simple.StringField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_سيمبل_هيدين_فيلد": "wtforms.fields.simple.HiddenField",
    "دبليو_تي_فورمز_فيلدس_سيمبل_يميل_فيلد": "wtforms.fields.simple.EmailField",
    "دبليو_تي_فورمز_فيلدس_فورم_فورم_فيلد": "wtforms.fields.form.FormField",
    "دبليو_تي_فورمز_فيلدس_فورم_فورم_فيلد_بروسيس": "wtforms.fields.form.FormField.process",
    "دبليو_تي_فورمز_فيلدس_فورم_فورم_فيلد_بوبولات_وبج": "wtforms.fields.form.FormField.populate_obj",
    "دبليو_تي_فورمز_فيلدس_فورم_فورم_فيلد_بوست_بروسيس": "wtforms.fields.form.FormField.post_process",
    "دبليو_تي_فورمز_فيلدس_فورم_فورم_فيلد_فاليدات": "wtforms.fields.form.FormField.validate",
    "دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة": "wtforms.fields.list.FieldList",
    "دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_أدرج_ينتري": "wtforms.fields.list.FieldList.insert_entry",
    "دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_ألحق_ينتري": "wtforms.fields.list.FieldList.append_entry",
    "دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_اسحب_ينتري": "wtforms.fields.list.FieldList.pop_entry",
    "دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_بروسيس": "wtforms.fields.list.FieldList.process",
    "دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_بوبولات_وبج": "wtforms.fields.list.FieldList.populate_obj",
    "دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_بوست_بروسيس": "wtforms.fields.list.FieldList.post_process",
    "دبليو_تي_فورمز_فيلدس_قائمة_فيلد_قائمة_فاليدات": "wtforms.fields.list.FieldList.validate",
    "دبليو_تي_فورمز_فيلدس_كور_أعلام": "wtforms.fields.core.Flags",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد": "wtforms.fields.core.Field",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد_بر_فاليدات": "wtforms.fields.core.Field.pre_validate",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد_بروسيس": "wtforms.fields.core.Field.process",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد_بروسيس_بيانات": "wtforms.fields.core.Field.process_data",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد_بروسيس_فورمداتا": "wtforms.fields.core.Field.process_formdata",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد_بوبولات_وبج": "wtforms.fields.core.Field.populate_obj",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد_بوست_بروسيس": "wtforms.fields.core.Field.post_process",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد_بوست_فاليدات": "wtforms.fields.core.Field.post_validate",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد_تشيك_فاليداتورس": "wtforms.fields.core.Field.check_validators",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد_جيتيكست": "wtforms.fields.core.Field.gettext",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد_داتاليست": "wtforms.fields.core.Field.datalist",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد_فاليدات": "wtforms.fields.core.Field.validate",
    "دبليو_تي_فورمز_فيلدس_كور_فيلد_نجيتيكست": "wtforms.fields.core.Field.ngettext",
    "دبليو_تي_فورمز_فيلدس_كور_لابيل": "wtforms.fields.core.Label",
    "دبليو_تي_فورمز_فيلدس_كور_ونباوند_فيلد": "wtforms.fields.core.UnboundField",
    "دبليو_تي_فورمز_فيلدس_كور_ونباوند_فيلد_بيند": "wtforms.fields.core.UnboundField.bind",
    "دبليو_تي_فورمز_فيلدس_نوميريك_ديسيمال_فيلد": "wtforms.fields.numeric.DecimalField",
    "دبليو_تي_فورمز_فيلدس_نوميريك_ديسيمال_فيلد_بروسيس_فورمداتا": "wtforms.fields.numeric.DecimalField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_نوميريك_ديسيمال_مدى_فيلد": "wtforms.fields.numeric.DecimalRangeField",
    "دبليو_تي_فورمز_فيلدس_نوميريك_عشري_فيلد": "wtforms.fields.numeric.FloatField",
    "دبليو_تي_فورمز_فيلدس_نوميريك_عشري_فيلد_بروسيس_فورمداتا": "wtforms.fields.numeric.FloatField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_نوميريك_لغة_اوار_رقم_فيلد": "wtforms.fields.numeric.LocaleAwareNumberField",
    "دبليو_تي_فورمز_فيلدس_نوميريك_ينتيجير_فيلد": "wtforms.fields.numeric.IntegerField",
    "دبليو_تي_فورمز_فيلدس_نوميريك_ينتيجير_فيلد_بروسيس_بيانات": "wtforms.fields.numeric.IntegerField.process_data",
    "دبليو_تي_فورمز_فيلدس_نوميريك_ينتيجير_فيلد_بروسيس_فورمداتا": "wtforms.fields.numeric.IntegerField.process_formdata",
    "دبليو_تي_فورمز_فيلدس_نوميريك_ينتيجير_مدى_فيلد": "wtforms.fields.numeric.IntegerRangeField",
    "دبليو_تي_فورمز_كسرف_سيسيون_سيسيون_CSRF": "wtforms.csrf.session.SessionCSRF",
    "دبليو_تي_فورمز_كسرف_سيسيون_سيسيون_CSRF_جينيرات_كسرف_توكين": "wtforms.csrf.session.SessionCSRF.generate_csrf_token",
    "دبليو_تي_فورمز_كسرف_سيسيون_سيسيون_CSRF_سيتوب_فورم": "wtforms.csrf.session.SessionCSRF.setup_form",
    "دبليو_تي_فورمز_كسرف_سيسيون_سيسيون_CSRF_فاليدات_كسرف_توكين": "wtforms.csrf.session.SessionCSRF.validate_csrf_token",
    "دبليو_تي_فورمز_كسرف_سيسيون_سيسيون_CSRF_نو": "wtforms.csrf.session.SessionCSRF.now",
    "دبليو_تي_فورمز_كسرف_كور_CSRF": "wtforms.csrf.core.CSRF",
    "دبليو_تي_فورمز_كسرف_كور_CSRF_توكين_فيلد": "wtforms.csrf.core.CSRFTokenField",
    "دبليو_تي_فورمز_كسرف_كور_CSRF_توكين_فيلد_بر_فاليدات": "wtforms.csrf.core.CSRFTokenField.pre_validate",
    "دبليو_تي_فورمز_كسرف_كور_CSRF_توكين_فيلد_بروسيس": "wtforms.csrf.core.CSRFTokenField.process",
    "دبليو_تي_فورمز_كسرف_كور_CSRF_توكين_فيلد_بوبولات_وبج": "wtforms.csrf.core.CSRFTokenField.populate_obj",
    "دبليو_تي_فورمز_كسرف_كور_CSRF_جينيرات_كسرف_توكين": "wtforms.csrf.core.CSRF.generate_csrf_token",
    "دبليو_تي_فورمز_كسرف_كور_CSRF_سيتوب_فورم": "wtforms.csrf.core.CSRF.setup_form",
    "دبليو_تي_فورمز_كسرف_كور_CSRF_فاليدات_كسرف_توكين": "wtforms.csrf.core.CSRF.validate_csrf_token",
    "دبليو_تي_فورمز_ميتا_افتراضي_ميتا": "wtforms.meta.DefaultMeta",
    "دبليو_تي_فورمز_ميتا_افتراضي_ميتا_بويلد_كسرف": "wtforms.meta.DefaultMeta.build_csrf",
    "دبليو_تي_فورمز_ميتا_افتراضي_ميتا_بيند_فيلد": "wtforms.meta.DefaultMeta.bind_field",
    "دبليو_تي_فورمز_ميتا_افتراضي_ميتا_جلب_ترانسلاتيونس": "wtforms.meta.DefaultMeta.get_translations",
    "دبليو_تي_فورمز_ميتا_افتراضي_ميتا_حدّث_قيم": "wtforms.meta.DefaultMeta.update_values",
    "دبليو_تي_فورمز_ميتا_افتراضي_ميتا_ريندير_فيلد": "wtforms.meta.DefaultMeta.render_field",
    "دبليو_تي_فورمز_ميتا_افتراضي_ميتا_وراب_فورمداتا": "wtforms.meta.DefaultMeta.wrap_formdata",
    "دبليو_تي_فورمز_وتيلس_كلين_تاريخ_ووقت_فورمات_فور_ستربتيم": "wtforms.utils.clean_datetime_format_for_strptime",
    "دبليو_تي_فورمز_وتيلس_ونسيت_قيمة": "wtforms.utils.UnsetValue",
    "دبليو_تي_فورمز_وتيلس_ويبوب_ينبوت_غلاف": "wtforms.utils.WebobInputWrapper",
    "دبليو_تي_فورمز_وتيلس_ويبوب_ينبوت_غلاف_جيتليست": "wtforms.utils.WebobInputWrapper.getlist",
    "دبليو_تي_فورمز_ويدجيتس_كور_URL_ينبوت": "wtforms.widgets.core.URLInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_أسبوع_ينبوت": "wtforms.widgets.core.WeekInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_باسورد_ينبوت": "wtforms.widgets.core.PasswordInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_بوتون": "wtforms.widgets.core.Button",
    "دبليو_تي_فورمز_ويدجيتس_كور_بوتون_هتمل_بارامس": "wtforms.widgets.core.Button.html_params",
    "دبليو_تي_فورمز_ويدجيتس_كور_بيانات_قائمة_ويدجيت": "wtforms.widgets.core.DataListWidget",
    "دبليو_تي_فورمز_ويدجيتس_كور_تابل_ويدجيت": "wtforms.widgets.core.TableWidget",
    "دبليو_تي_فورمز_ويدجيتس_كور_تاريخ_وقت_لوكال_ينبوت": "wtforms.widgets.core.DateTimeLocalInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_تاريخ_وقت_ينبوت": "wtforms.widgets.core.DateTimeInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_تاريخ_ينبوت": "wtforms.widgets.core.DateInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_تشيكبوكس_ينبوت": "wtforms.widgets.core.CheckboxInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_تيل_ينبوت": "wtforms.widgets.core.TelInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_خيار": "wtforms.widgets.core.Option",
    "دبليو_تي_فورمز_ويدجيتس_كور_راديو_ينبوت": "wtforms.widgets.core.RadioInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_رقم_ينبوت": "wtforms.widgets.core.NumberInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_سوبميت_ينبوت": "wtforms.widgets.core.SubmitInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_سيرتش_ينبوت": "wtforms.widgets.core.SearchInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_سيليكت": "wtforms.widgets.core.Select",
    "دبليو_تي_فورمز_ويدجيتس_كور_سيليكت_ريندير_خيار": "wtforms.widgets.core.Select.render_option",
    "دبليو_تي_فورمز_ويدجيتس_كور_شهر_ينبوت": "wtforms.widgets.core.MonthInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_قائمة_ويدجيت": "wtforms.widgets.core.ListWidget",
    "دبليو_تي_فورمز_ويدجيتس_كور_كلين_مفتاح": "wtforms.widgets.core.clean_key",
    "دبليو_تي_فورمز_ويدجيتس_كور_كولور_ينبوت": "wtforms.widgets.core.ColorInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_مدى_ينبوت": "wtforms.widgets.core.RangeInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_ملف_ينبوت": "wtforms.widgets.core.FileInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_نص_اري": "wtforms.widgets.core.TextArea",
    "دبليو_تي_فورمز_ويدجيتس_كور_نص_ينبوت": "wtforms.widgets.core.TextInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_هتمل_بارامس": "wtforms.widgets.core.html_params",
    "دبليو_تي_فورمز_ويدجيتس_كور_هيدين_ينبوت": "wtforms.widgets.core.HiddenInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_وقت_ينبوت": "wtforms.widgets.core.TimeInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_يميل_ينبوت": "wtforms.widgets.core.EmailInput",
    "دبليو_تي_فورمز_ويدجيتس_كور_ينبوت": "wtforms.widgets.core.Input",
    "دبليو_تي_فورمز_ويدجيتس_كور_ينبوت_هتمل_بارامس": "wtforms.widgets.core.Input.html_params",
}

WTFORMS_CONSTS = {
    "دبليو_تي_فورمز_كسرف_سيسيون_سيسيون_CSRF_TIME_فورمات": "wtforms.csrf.session.SessionCSRF.TIME_FORMAT",
}

IMPORT_MODULES = ['wtforms', 'wtforms.csrf.core', 'wtforms.csrf.session', 'wtforms.datalist', 'wtforms.fields.choices', 'wtforms.fields.core', 'wtforms.fields.datetime', 'wtforms.fields.form', 'wtforms.fields.list', 'wtforms.fields.numeric', 'wtforms.fields.simple', 'wtforms.form', 'wtforms.i18n', 'wtforms.meta', 'wtforms.utils', 'wtforms.validators', 'wtforms.widgets.core']
IMPORT_CHECK = r"(?<![\w.])(?:wtforms)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WTFORMS_HELP = [
    "# wtforms - نماذج الويب",
]

_WTFORMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wtforms_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WTFORMS_CONSTS:
        return WTFORMS_CONSTS[word]
    if word in WTFORMS_FUNCS:
        return WTFORMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WTFORMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WTFORMS_TOKEN.sub(_wtforms_replace, text)
