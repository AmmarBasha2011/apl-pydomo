"""مولّد تلقائياً — مكتبة pydomo لـ APL.

مكتبة pydomo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydomo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDOMO_FUNCS = {
    "بيدومو_ترانسبورت_HTTP_ميثود": "pydomo.Transport.HTTPMethod",
    "بيدومو_ترانسبورت_دومو_API_ترانسبورت": "pydomo.Transport.DomoAPITransport",
    "بيدومو_ترانسبورت_دومو_API_ترانسبورت_احذف": "pydomo.Transport.DomoAPITransport.delete",
    "بيدومو_ترانسبورت_دومو_API_ترانسبورت_باتش": "pydomo.Transport.DomoAPITransport.patch",
    "بيدومو_ترانسبورت_دومو_API_ترانسبورت_بوت": "pydomo.Transport.DomoAPITransport.put",
    "بيدومو_ترانسبورت_دومو_API_ترانسبورت_بوت_جزيب": "pydomo.Transport.DomoAPITransport.put_gzip",
    "بيدومو_ترانسبورت_دومو_API_ترانسبورت_بوت_كسف": "pydomo.Transport.DomoAPITransport.put_csv",
    "بيدومو_ترانسبورت_دومو_API_ترانسبورت_بوست": "pydomo.Transport.DomoAPITransport.post",
    "بيدومو_ترانسبورت_دومو_API_ترانسبورت_جلب": "pydomo.Transport.DomoAPITransport.get",
    "بيدومو_ترانسبورت_دومو_API_ترانسبورت_جلب_كسف": "pydomo.Transport.DomoAPITransport.get_csv",
    "بيدومو_ترانسبورت_دومو_API_ترانسبورت_ريكويست": "pydomo.Transport.DomoAPITransport.request",
    "بيدومو_ترانسبورت_دومو_API_ترانسبورت_فرّغ_ريسبونس": "pydomo.Transport.DomoAPITransport.dump_response",
    "بيدومو_جراوبس_جراوبس_موديل_إنشاء_جمّع_ريكويست": "pydomo.groups.GroupsModel.CreateGroupRequest",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_بوليسي": "pydomo.datasets.DataSetModel.Policy",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_بوليسي_صفّي": "pydomo.datasets.DataSetModel.PolicyFilter",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_بوليسي_نوع": "pydomo.datasets.DataSetModel.PolicyType",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_بيانات_ضبط_ريكويست": "pydomo.datasets.DataSetModel.DataSetRequest",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_حدّث_ميثود": "pydomo.datasets.DataSetModel.UpdateMethod",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_ستشيما": "pydomo.datasets.DataSetModel.Schema",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_سورتينج": "pydomo.datasets.DataSetModel.Sorting",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور": "pydomo.datasets.DataSetModel.FilterOperator",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن": "pydomo.datasets.DataSetModel.Column",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع": "pydomo.datasets.DataSetModel.ColumnType",
    "بيدومو_دومو": "pydomo.Domo",
    "بيدومو_دومو_API_كلينت_دومو_API_كلينت": "pydomo.DomoAPIClient.DomoAPIClient",
    "بيدومو_دومو_API_كلينت_دومو_API_كلينت_برينت_جسون": "pydomo.DomoAPIClient.DomoAPIClient.print_json",
    "بيدومو_دومو_اكاونتس_إنشاء": "pydomo.Domo.accounts_create",
    "بيدومو_دومو_اكاونتس_احذف": "pydomo.Domo.accounts_delete",
    "بيدومو_دومو_اكاونتس_جلب": "pydomo.Domo.accounts_get",
    "بيدومو_دومو_اكاونتس_حدّث": "pydomo.Domo.accounts_update",
    "بيدومو_دومو_اكاونتس_قائمة": "pydomo.Domo.accounts_list",
    "بيدومو_دومو_باج_إنشاء": "pydomo.Domo.page_create",
    "بيدومو_دومو_باج_احذف": "pydomo.Domo.page_delete",
    "بيدومو_دومو_باج_جلب": "pydomo.Domo.page_get",
    "بيدومو_دومو_باج_جلب_كوليكتيونس": "pydomo.Domo.page_get_collections",
    "بيدومو_دومو_باج_حدّث": "pydomo.Domo.page_update",
    "بيدومو_دومو_باج_قائمة": "pydomo.Domo.page_list",
    "بيدومو_دومو_بدب_إنشاء": "pydomo.Domo.pdp_create",
    "بيدومو_دومو_بدب_احذف": "pydomo.Domo.pdp_delete",
    "بيدومو_دومو_بدب_حدّث": "pydomo.Domo.pdp_update",
    "بيدومو_دومو_بدب_قائمة": "pydomo.Domo.pdp_list",
    "بيدومو_دومو_جراوبس_أضف_وسيرس": "pydomo.Domo.groups_add_users",
    "بيدومو_دومو_جراوبس_إنشاء": "pydomo.Domo.groups_create",
    "بيدومو_دومو_جراوبس_احذف": "pydomo.Domo.groups_delete",
    "بيدومو_دومو_جراوبس_احذف_وسيرس": "pydomo.Domo.groups_remove_users",
    "بيدومو_دومو_جراوبس_جلب": "pydomo.Domo.groups_get",
    "بيدومو_دومو_جراوبس_قائمة": "pydomo.Domo.groups_list",
    "بيدومو_دومو_جراوبس_قائمة_وسيرس": "pydomo.Domo.groups_list_users",
    "بيدومو_دومو_دس_إنشاء": "pydomo.Domo.ds_create",
    "بيدومو_دومو_دس_احذف": "pydomo.Domo.ds_delete",
    "بيدومو_دومو_دس_جلب": "pydomo.Domo.ds_get",
    "بيدومو_دومو_دس_جلب_قاموس": "pydomo.Domo.ds_get_dict",
    "بيدومو_دومو_دس_حدّث": "pydomo.Domo.ds_update",
    "بيدومو_دومو_دس_قائمة": "pydomo.Domo.ds_list",
    "بيدومو_دومو_دس_كويري": "pydomo.Domo.ds_query",
    "بيدومو_دومو_دس_ميتا": "pydomo.Domo.ds_meta",
    "بيدومو_دومو_كوليكتيونس_إنشاء": "pydomo.Domo.collections_create",
    "بيدومو_دومو_كوليكتيونس_احذف": "pydomo.Domo.collections_delete",
    "بيدومو_دومو_كوليكتيونس_حدّث": "pydomo.Domo.collections_update",
    "بيدومو_دومو_وسيرس_أضف": "pydomo.Domo.users_add",
    "بيدومو_دومو_وسيرس_احذف": "pydomo.Domo.users_delete",
    "بيدومو_دومو_وسيرس_جلب": "pydomo.Domo.users_get",
    "بيدومو_دومو_وسيرس_حدّث": "pydomo.Domo.users_update",
    "بيدومو_دومو_وسيرس_قائمة": "pydomo.Domo.users_list",
    "بيدومو_ستريمس_ستريمس_موديل_إنشاء_تدفق_ريكويست": "pydomo.streams.StreamsModel.CreateStreamRequest",
    "بيدومو_ستريمس_ستريمس_موديل_حدّث_ميثود": "pydomo.streams.StreamsModel.UpdateMethod",
    "بيدومو_وسيرس_وسيرس_موديل_إنشاء_وسير_ريكويست": "pydomo.users.UsersModel.CreateUserRequest",
}

PYDOMO_CONSTS = {
    "بيدومو_DOMO": "pydomo.DOMO",
    "بيدومو_ترانسبورت_HTTP_ميثود_GET": "pydomo.Transport.HTTPMethod.GET",
    "بيدومو_ترانسبورت_HTTP_ميثود_PATCH": "pydomo.Transport.HTTPMethod.PATCH",
    "بيدومو_ترانسبورت_HTTP_ميثود_POST": "pydomo.Transport.HTTPMethod.POST",
    "بيدومو_ترانسبورت_HTTP_ميثود_PUT": "pydomo.Transport.HTTPMethod.PUT",
    "بيدومو_ترانسبورت_HTTP_ميثود_احذف": "pydomo.Transport.HTTPMethod.DELETE",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_بوليسي_نوع_USER": "pydomo.datasets.DataSetModel.PolicyType.USER",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_بوليسي_نوع_سيستيم": "pydomo.datasets.DataSetModel.PolicyType.SYSTEM",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_حدّث_ميثود_ألحق": "pydomo.datasets.DataSetModel.UpdateMethod.APPEND",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_حدّث_ميثود_ريبلاك": "pydomo.datasets.DataSetModel.UpdateMethod.REPLACE",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_سورتينج_CARD_COUNT": "pydomo.datasets.DataSetModel.Sorting.CARD_COUNT",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_سورتينج_NAME": "pydomo.datasets.DataSetModel.Sorting.NAME",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_سورتينج_ستاتوس": "pydomo.datasets.DataSetModel.Sorting.STATUS",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_سورتينج_وبداتيد": "pydomo.datasets.DataSetModel.Sorting.UPDATED",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_ENDS_WITH": "pydomo.datasets.DataSetModel.FilterOperator.ENDS_WITH",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_LESS_THAN": "pydomo.datasets.DataSetModel.FilterOperator.LESS_THAN",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_LESS_THAN_EQUAL": "pydomo.datasets.DataSetModel.FilterOperator.LESS_THAN_EQUAL",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_LIKE": "pydomo.datasets.DataSetModel.FilterOperator.LIKE",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_بيتوين": "pydomo.datasets.DataSetModel.FilterOperator.BETWEEN",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_بيجينس_WITH": "pydomo.datasets.DataSetModel.FilterOperator.BEGINS_WITH",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_جريتير_THAN": "pydomo.datasets.DataSetModel.FilterOperator.GREATER_THAN",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_جريتير_THAN_EQUAL": "pydomo.datasets.DataSetModel.FilterOperator.GREATER_THAN_EQUAL",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_يحتوي": "pydomo.datasets.DataSetModel.FilterOperator.CONTAINS",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_صفّي_وبيراتور_يكوالس": "pydomo.datasets.DataSetModel.FilterOperator.EQUALS",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع_DATE": "pydomo.datasets.DataSetModel.ColumnType.DATE",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع_LONG": "pydomo.datasets.DataSetModel.ColumnType.LONG",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع_تاريخ_ووقت": "pydomo.datasets.DataSetModel.ColumnType.DATETIME",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع_داوبل": "pydomo.datasets.DataSetModel.ColumnType.DOUBLE",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع_ديسيمال": "pydomo.datasets.DataSetModel.ColumnType.DECIMAL",
    "بيدومو_داتاسيتس_بيانات_ضبط_موديل_كولومن_نوع_نص": "pydomo.datasets.DataSetModel.ColumnType.STRING",
    "بيدومو_ستريمس_ستريمس_موديل_حدّث_ميثود_ألحق": "pydomo.streams.StreamsModel.UpdateMethod.APPEND",
    "بيدومو_ستريمس_ستريمس_موديل_حدّث_ميثود_ريبلاك": "pydomo.streams.StreamsModel.UpdateMethod.REPLACE",
}

IMPORT_MODULES = ['pydomo', 'pydomo.DomoAPIClient', 'pydomo.Transport', 'pydomo.accounts.AccountClient', 'pydomo.common.DomoObject', 'pydomo.datasets.DataSetClient', 'pydomo.datasets.DataSetModel', 'pydomo.groups.GroupClient', 'pydomo.groups.GroupsModel', 'pydomo.pages.PageClient', 'pydomo.streams.StreamClient', 'pydomo.streams.StreamsModel', 'pydomo.users.UserClient', 'pydomo.users.UsersModel', 'pydomo.utilities.UtilitiesClient']
IMPORT_CHECK = r"(?<![\w.])(?:pydomo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDOMO_HELP = [
    "# pydomo - مكتبة pydomo للغة APL",
]

_PYDOMO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydomo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDOMO_CONSTS:
        return PYDOMO_CONSTS[word]
    if word in PYDOMO_FUNCS:
        return PYDOMO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDOMO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDOMO_TOKEN.sub(_pydomo_replace, text)
