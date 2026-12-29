Last updated: 2026-12-06

# مكتبة pydomo للغة APL

مكتبة pydomo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydomo`.

## التثبيت

```
عمار مكتبة تحميل pydomo
```

أو من داخل مشروعك:

```apl
استورد pydomo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydomo`، فلازم تكون متسطبة:

```
pip install pydomo
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 67، الثوابت: 32).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيدومو_ترانسبورت_HTTP_ميثود` | `pydomo.Transport.HTTPMethod` | دالة |
| `بيدومو_ترانسبورت_دومو_API_ترانسبورت` | `pydomo.Transport.DomoAPITransport` | دالة |
| `بيدومو_ترانسبورت_دومو_API_ترانسبورت_احذف` | `pydomo.Transport.DomoAPITransport.delete` | دالة |
| `بيدومو_ترانسبورت_دومو_API_ترانسبورت_باتش` | `pydomo.Transport.DomoAPITransport.patch` | دالة |
| `بيدومو_ترانسبورت_دومو_API_ترانسبورت_بوت` | `pydomo.Transport.DomoAPITransport.put` | دالة |
| `بيدومو_ترانسبورت_دومو_API_ترانسبورت_بوت_جزيب` | `pydomo.Transport.DomoAPITransport.put_gzip` | دالة |
| `بيدومو_ترانسبورت_دومو_API_ترانسبورت_بوت_كسف` | `pydomo.Transport.DomoAPITransport.put_csv` | دالة |
| `بيدومو_ترانسبورت_دومو_API_ترانسبورت_بوست` | `pydomo.Transport.DomoAPITransport.post` | دالة |
| `بيدومو_ترانسبورت_دومو_API_ترانسبورت_جلب` | `pydomo.Transport.DomoAPITransport.get` | دالة |
| `بيدومو_ترانسبورت_دومو_API_ترانسبورت_جلب_كسف` | `pydomo.Transport.DomoAPITransport.get_csv` | دالة |
| `بيدومو_ترانسبورت_دومو_API_ترانسبورت_ريكويست` | `pydomo.Transport.DomoAPITransport.request` | دالة |
| `بيدومو_ترانسبورت_دومو_API_ترانسبورت_فرّغ_ريسبونس` | `pydomo.Transport.DomoAPITransport.dump_response` | دالة |
| `بيدومو_جراوبس_جراوبس_موديل_إنشاء_جمّع_ريكويست` | `pydomo.groups.GroupsModel.CreateGroupRequest` | دالة |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_بوليسي` | `pydomo.datasets.DataSetModel.Policy` | دالة |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_بوليسي_صفّي` | `pydomo.datasets.DataSetModel.PolicyFilter` | دالة |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_بوليسي_نوع` | `pydomo.datasets.DataSetModel.PolicyType` | دالة |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_بيانات_ضبط_ريكويست` | `pydomo.datasets.DataSetModel.DataSetRequest` | دالة |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_حدّث_ميثود` | `pydomo.datasets.DataSetModel.UpdateMethod` | دالة |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_ستشيما` | `pydomo.datasets.DataSetModel.Schema` | دالة |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_سورتينج` | `pydomo.datasets.DataSetModel.Sorting` | دالة |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور` | `pydomo.datasets.DataSetModel.FilterOperator` | دالة |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن` | `pydomo.datasets.DataSetModel.Column` | دالة |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع` | `pydomo.datasets.DataSetModel.ColumnType` | دالة |
| `بيدومو_دومو` | `pydomo.Domo` | دالة |
| `بيدومو_دومو_API_كلينت_دومو_API_كلينت` | `pydomo.DomoAPIClient.DomoAPIClient` | دالة |
| `بيدومو_دومو_API_كلينت_دومو_API_كلينت_برينت_جسون` | `pydomo.DomoAPIClient.DomoAPIClient.print_json` | دالة |
| `بيدومو_دومو_اكاونتس_إنشاء` | `pydomo.Domo.accounts_create` | دالة |
| `بيدومو_دومو_اكاونتس_احذف` | `pydomo.Domo.accounts_delete` | دالة |
| `بيدومو_دومو_اكاونتس_جلب` | `pydomo.Domo.accounts_get` | دالة |
| `بيدومو_دومو_اكاونتس_حدّث` | `pydomo.Domo.accounts_update` | دالة |
| `بيدومو_دومو_اكاونتس_قائمة` | `pydomo.Domo.accounts_list` | دالة |
| `بيدومو_دومو_باج_إنشاء` | `pydomo.Domo.page_create` | دالة |
| `بيدومو_دومو_باج_احذف` | `pydomo.Domo.page_delete` | دالة |
| `بيدومو_دومو_باج_جلب` | `pydomo.Domo.page_get` | دالة |
| `بيدومو_دومو_باج_جلب_كوليكتيونس` | `pydomo.Domo.page_get_collections` | دالة |
| `بيدومو_دومو_باج_حدّث` | `pydomo.Domo.page_update` | دالة |
| `بيدومو_دومو_باج_قائمة` | `pydomo.Domo.page_list` | دالة |
| `بيدومو_دومو_بدب_إنشاء` | `pydomo.Domo.pdp_create` | دالة |
| `بيدومو_دومو_بدب_احذف` | `pydomo.Domo.pdp_delete` | دالة |
| `بيدومو_دومو_بدب_حدّث` | `pydomo.Domo.pdp_update` | دالة |
| `بيدومو_دومو_بدب_قائمة` | `pydomo.Domo.pdp_list` | دالة |
| `بيدومو_دومو_جراوبس_أضف_وسيرس` | `pydomo.Domo.groups_add_users` | دالة |
| `بيدومو_دومو_جراوبس_إنشاء` | `pydomo.Domo.groups_create` | دالة |
| `بيدومو_دومو_جراوبس_احذف` | `pydomo.Domo.groups_delete` | دالة |
| `بيدومو_دومو_جراوبس_احذف_وسيرس` | `pydomo.Domo.groups_remove_users` | دالة |
| `بيدومو_دومو_جراوبس_جلب` | `pydomo.Domo.groups_get` | دالة |
| `بيدومو_دومو_جراوبس_قائمة` | `pydomo.Domo.groups_list` | دالة |
| `بيدومو_دومو_جراوبس_قائمة_وسيرس` | `pydomo.Domo.groups_list_users` | دالة |
| `بيدومو_دومو_دس_إنشاء` | `pydomo.Domo.ds_create` | دالة |
| `بيدومو_دومو_دس_احذف` | `pydomo.Domo.ds_delete` | دالة |
| `بيدومو_دومو_دس_جلب` | `pydomo.Domo.ds_get` | دالة |
| `بيدومو_دومو_دس_جلب_قاموس` | `pydomo.Domo.ds_get_dict` | دالة |
| `بيدومو_دومو_دس_حدّث` | `pydomo.Domo.ds_update` | دالة |
| `بيدومو_دومو_دس_قائمة` | `pydomo.Domo.ds_list` | دالة |
| `بيدومو_دومو_دس_كويري` | `pydomo.Domo.ds_query` | دالة |
| `بيدومو_دومو_دس_ميتا` | `pydomo.Domo.ds_meta` | دالة |
| `بيدومو_دومو_كوليكتيونس_إنشاء` | `pydomo.Domo.collections_create` | دالة |
| `بيدومو_دومو_كوليكتيونس_احذف` | `pydomo.Domo.collections_delete` | دالة |
| `بيدومو_دومو_كوليكتيونس_حدّث` | `pydomo.Domo.collections_update` | دالة |
| `بيدومو_دومو_وسيرس_أضف` | `pydomo.Domo.users_add` | دالة |
| `بيدومو_دومو_وسيرس_احذف` | `pydomo.Domo.users_delete` | دالة |
| `بيدومو_دومو_وسيرس_جلب` | `pydomo.Domo.users_get` | دالة |
| `بيدومو_دومو_وسيرس_حدّث` | `pydomo.Domo.users_update` | دالة |
| `بيدومو_دومو_وسيرس_قائمة` | `pydomo.Domo.users_list` | دالة |
| `بيدومو_ستريمس_ستريمس_موديل_إنشاء_تدفق_ريكويست` | `pydomo.streams.StreamsModel.CreateStreamRequest` | دالة |
| `بيدومو_ستريمس_ستريمس_موديل_حدّث_ميثود` | `pydomo.streams.StreamsModel.UpdateMethod` | دالة |
| `بيدومو_وسيرس_وسيرس_موديل_إنشاء_وسير_ريكويست` | `pydomo.users.UsersModel.CreateUserRequest` | دالة |
| `بيدومو_DOMO` | `pydomo.DOMO` | ثابت |
| `بيدومو_ترانسبورت_HTTP_ميثود_GET` | `pydomo.Transport.HTTPMethod.GET` | ثابت |
| `بيدومو_ترانسبورت_HTTP_ميثود_PATCH` | `pydomo.Transport.HTTPMethod.PATCH` | ثابت |
| `بيدومو_ترانسبورت_HTTP_ميثود_POST` | `pydomo.Transport.HTTPMethod.POST` | ثابت |
| `بيدومو_ترانسبورت_HTTP_ميثود_PUT` | `pydomo.Transport.HTTPMethod.PUT` | ثابت |
| `بيدومو_ترانسبورت_HTTP_ميثود_احذف` | `pydomo.Transport.HTTPMethod.DELETE` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_بوليسي_نوع_USER` | `pydomo.datasets.DataSetModel.PolicyType.USER` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_بوليسي_نوع_سيستيم` | `pydomo.datasets.DataSetModel.PolicyType.SYSTEM` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_حدّث_ميثود_ألحق` | `pydomo.datasets.DataSetModel.UpdateMethod.APPEND` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_حدّث_ميثود_ريبلاك` | `pydomo.datasets.DataSetModel.UpdateMethod.REPLACE` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_سورتينج_CARD_COUNT` | `pydomo.datasets.DataSetModel.Sorting.CARD_COUNT` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_سورتينج_NAME` | `pydomo.datasets.DataSetModel.Sorting.NAME` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_سورتينج_ستاتوس` | `pydomo.datasets.DataSetModel.Sorting.STATUS` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_سورتينج_وبداتيد` | `pydomo.datasets.DataSetModel.Sorting.UPDATED` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_ENDS_WITH` | `pydomo.datasets.DataSetModel.FilterOperator.ENDS_WITH` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_LESS_THAN` | `pydomo.datasets.DataSetModel.FilterOperator.LESS_THAN` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_LESS_THAN_EQUAL` | `pydomo.datasets.DataSetModel.FilterOperator.LESS_THAN_EQUAL` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_LIKE` | `pydomo.datasets.DataSetModel.FilterOperator.LIKE` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_بيتوين` | `pydomo.datasets.DataSetModel.FilterOperator.BETWEEN` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_بيجينس_WITH` | `pydomo.datasets.DataSetModel.FilterOperator.BEGINS_WITH` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_جريتير_THAN` | `pydomo.datasets.DataSetModel.FilterOperator.GREATER_THAN` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_جريتير_THAN_EQUAL` | `pydomo.datasets.DataSetModel.FilterOperator.GREATER_THAN_EQUAL` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_يحتوي` | `pydomo.datasets.DataSetModel.FilterOperator.CONTAINS` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_يكوالس` | `pydomo.datasets.DataSetModel.FilterOperator.EQUALS` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع_DATE` | `pydomo.datasets.DataSetModel.ColumnType.DATE` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع_LONG` | `pydomo.datasets.DataSetModel.ColumnType.LONG` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع_تاريخ_ووقت` | `pydomo.datasets.DataSetModel.ColumnType.DATETIME` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع_داوبل` | `pydomo.datasets.DataSetModel.ColumnType.DOUBLE` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع_ديسيمال` | `pydomo.datasets.DataSetModel.ColumnType.DECIMAL` | ثابت |
| `بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع_نص` | `pydomo.datasets.DataSetModel.ColumnType.STRING` | ثابت |
| `بيدومو_ستريمس_ستريمس_موديل_حدّث_ميثود_ألحق` | `pydomo.streams.StreamsModel.UpdateMethod.APPEND` | ثابت |
| `بيدومو_ستريمس_ستريمس_موديل_حدّث_ميثود_ريبلاك` | `pydomo.streams.StreamsModel.UpdateMethod.REPLACE` | ثابت |
