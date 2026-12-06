"""مولّد تلقائياً — مكتبة python_bcb لـ APL.

مكتبة bcb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bcb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_BCB_FUNCS = {
    "بكب_سجس_SGS_كود": "bcb.sgs.SGSCode",
    "بكب_سجس_SGS_كود_فروم_كود": "bcb.sgs.SGSCode.from_code",
    "بكب_سجس_SGS_كود_فروم_ناميد": "bcb.sgs.SGSCode.from_named",
    "بكب_سجس_اسينك_جلب": "bcb.sgs.async_get",
    "بكب_سجس_اسينك_جلب_جسون": "bcb.sgs.async_get_json",
    "بكب_سجس_جلب": "bcb.sgs.get",
    "بكب_سجس_جلب_جسون": "bcb.sgs.get_json",
    "بكب_سجس_ريجيونال_يكونومي_جلب_نون_بيرفورمينج_لونس": "bcb.sgs.regional_economy.get_non_performing_loans",
    "بكب_سجس_ريجيونال_يكونومي_جلب_نون_بيرفورمينج_لونس_كوديس": "bcb.sgs.regional_economy.get_non_performing_loans_codes",
    "بكب_كورينسي_اسينك_جلب": "bcb.currency.async_get",
    "بكب_كورينسي_امسح_ذاكرة_مؤقتة": "bcb.currency.clear_cache",
    "بكب_كورينسي_جلب": "bcb.currency.get",
    "بكب_كورينسي_جلب_كورينسي_قائمة": "bcb.currency.get_currency_list",
    "بكب_هتب_أغلق_اسينك_كلينت": "bcb.http.close_async_client",
    "بكب_هتب_اكلوس_اسينك_كلينت": "bcb.http.aclose_async_client",
    "بكب_هتب_جلب_اسينك_كلينت": "bcb.http.get_async_client",
    "بكب_هتب_جلب_كلينت": "bcb.http.get_client",
    "بكب_هتب_ريس_فور_ريكويست_خطأ": "bcb.http.raise_for_request_error",
    "بكب_هتب_ريس_فور_ستاتوس": "bcb.http.raise_for_status",
    "بكب_هتب_مهلة_كوارجس": "bcb.http.timeout_kwargs",
    "بكب_هتب_ويث_إعادة_محاولة": "bcb.http.with_retry",
    "بكب_وتيلس_تاريخ": "bcb.utils.Date",
    "بكب_وتيلس_تاريخ_فورمات": "bcb.utils.Date.format",
    "بكب_وداتا_ابي_O_بيانات_API": "bcb.odata.api.ODataAPI",
    "بكب_وداتا_ابي_PTAX": "bcb.odata.api.PTAX",
    "بكب_وداتا_ابي_SPI": "bcb.odata.api.SPI",
    "بكب_وداتا_ابي_أساس_O_بيانات_API": "bcb.odata.api.BaseODataAPI",
    "بكب_وداتا_ابي_أساس_O_بيانات_API_جلب_يندبوينت": "bcb.odata.api.BaseODataAPI.get_endpoint",
    "بكب_وداتا_ابي_أساس_O_بيانات_API_ديسكريب": "bcb.odata.api.BaseODataAPI.describe",
    "بكب_وداتا_ابي_بوستوس_اتينديمينتو_كوريسبوندينتيس_بور_ينستيتويكاو_فينانسيرا": "bcb.odata.api.PostosAtendimentoCorrespondentesPorInstituicaoFinanceira",
    "بكب_وداتا_ابي_بوستوس_اتينديمينتو_يليترونيكو_بور_ينستيتويكاو_فينانسيرا": "bcb.odata.api.PostosAtendimentoEletronicoPorInstituicaoFinanceira",
    "بكب_وداتا_ابي_تاريفاس_بانكارياس_بور_سيرفيكو": "bcb.odata.api.TarifasBancariasPorServico",
    "بكب_وداتا_ابي_تاريفاس_بانكارياس_بور_ينستيتويكاو_فينانسيرا": "bcb.odata.api.TarifasBancariasPorInstituicaoFinanceira",
    "بكب_وداتا_ابي_تاكسا_جوروس": "bcb.odata.api.TaxaJuros",
    "بكب_وداتا_ابي_دينهيرو_سيركولاكاو": "bcb.odata.api.DinheiroCirculacao",
    "بكب_وداتا_ابي_ميركادو_يموبيلياريو": "bcb.odata.api.MercadoImobiliario",
    "بكب_وداتا_ابي_يستاتيستيكاس_STR": "bcb.odata.api.EstatisticasSTR",
    "بكب_وداتا_ابي_يفداتا": "bcb.odata.api.IFDATA",
    "بكب_وداتا_ابي_يكسبيكتاتيفاس": "bcb.odata.api.Expectativas",
    "بكب_وداتا_ابي_يندبوينت": "bcb.odata.api.Endpoint",
    "بكب_وداتا_ابي_يندبوينت_اسينك_جلب": "bcb.odata.api.Endpoint.async_get",
    "بكب_وداتا_ابي_يندبوينت_اسينك_كويري": "bcb.odata.api.Endpoint.async_query",
    "بكب_وداتا_ابي_يندبوينت_جلب": "bcb.odata.api.Endpoint.get",
    "بكب_وداتا_ابي_يندبوينت_كويري": "bcb.odata.api.Endpoint.query",
    "بكب_وداتا_ابي_يندبوينت_كويري_2": "bcb.odata.api.EndpointQuery",
    "بكب_وداتا_ابي_يندبوينت_كويري_اسينك_كوليكت": "bcb.odata.api.EndpointQuery.async_collect",
    "بكب_وداتا_ابي_يندبوينت_كويري_كوليكت": "bcb.odata.api.EndpointQuery.collect",
    "بكب_وداتا_ابي_يندبوينت_ميتا": "bcb.odata.api.EndpointMeta",
    "بكب_وداتا_فراميورك_O_بيانات_باراميتير": "bcb.odata.framework.ODataParameter",
    "بكب_وداتا_فراميورك_O_بيانات_باراميتير_فورمات": "bcb.odata.framework.ODataParameter.format",
    "بكب_وداتا_فراميورك_O_بيانات_بروبيرتي": "bcb.odata.framework.ODataProperty",
    "بكب_وداتا_فراميورك_O_بيانات_بروبيرتي_اسك": "bcb.odata.framework.ODataProperty.asc",
    "بكب_وداتا_فراميورك_O_بيانات_بروبيرتي_ديسك": "bcb.odata.framework.ODataProperty.desc",
    "بكب_وداتا_فراميورك_O_بيانات_بروبيرتي_صفّي": "bcb.odata.framework.ODataPropertyFilter",
    "بكب_وداتا_فراميورك_O_بيانات_بروبيرتي_صفّي_ستاتيمينت": "bcb.odata.framework.ODataPropertyFilter.statement",
    "بكب_وداتا_فراميورك_O_بيانات_بروبيرتي_وردير_حسب": "bcb.odata.framework.ODataPropertyOrderBy",
    "بكب_وداتا_فراميورك_O_بيانات_سيرفيك": "bcb.odata.framework.ODataService",
    "بكب_وداتا_فراميورك_O_بيانات_سيرفيك_ديسكريب": "bcb.odata.framework.ODataService.describe",
    "بكب_وداتا_فراميورك_O_بيانات_سيرفيك_كويري": "bcb.odata.framework.ODataService.query",
    "بكب_وداتا_فراميورك_O_بيانات_صفّي_يكسبريسيون": "bcb.odata.framework.ODataFilterExpression",
    "بكب_وداتا_فراميورك_O_بيانات_صفّي_يكسبريسيون_ستاتيمينت": "bcb.odata.framework.ODataFilterExpression.statement",
    "بكب_وداتا_فراميورك_O_بيانات_فونكتيون": "bcb.odata.framework.ODataFunction",
    "بكب_وداتا_فراميورك_O_بيانات_فونكتيون_يمبورت": "bcb.odata.framework.ODataFunctionImport",
    "بكب_وداتا_فراميورك_O_بيانات_فونكتيون_يمبورت_ديسكريب": "bcb.odata.framework.ODataFunctionImport.describe",
    "بكب_وداتا_فراميورك_O_بيانات_كومبينيد_صفّي": "bcb.odata.framework.ODataCombinedFilter",
    "بكب_وداتا_فراميورك_O_بيانات_كومبينيد_صفّي_ستاتيمينت": "bcb.odata.framework.ODataCombinedFilter.statement",
    "بكب_وداتا_فراميورك_O_بيانات_كويري": "bcb.odata.framework.ODataQuery",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_اسينك_كوليكت": "bcb.odata.framework.ODataQuery.async_collect",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_اسينك_نص": "bcb.odata.framework.ODataQuery.async_text",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_باراميتيرس": "bcb.odata.framework.ODataQuery.parameters",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_حد": "bcb.odata.framework.ODataQuery.limit",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_راو": "bcb.odata.framework.ODataQuery.raw",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_ريسيت": "bcb.odata.framework.ODataQuery.reset",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_سكيب": "bcb.odata.framework.ODataQuery.skip",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_سيليكت": "bcb.odata.framework.ODataQuery.select",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_شو": "bcb.odata.framework.ODataQuery.show",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_صفّي": "bcb.odata.framework.ODataQuery.filter",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_فورمات": "bcb.odata.framework.ODataQuery.format",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_كوليكت": "bcb.odata.framework.ODataQuery.collect",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_نص": "bcb.odata.framework.ODataQuery.text",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_وداتا_ورل": "bcb.odata.framework.ODataQuery.odata_url",
    "بكب_وداتا_فراميورك_O_بيانات_كويري_ورديربي": "bcb.odata.framework.ODataQuery.orderby",
    "بكب_وداتا_فراميورك_O_بيانات_ميتاداتا": "bcb.odata.framework.ODataMetadata",
    "بكب_وداتا_فراميورك_O_بيانات_نهاية_بوينت": "bcb.odata.framework.ODataEndPoint",
    "بكب_وداتا_فراميورك_O_بيانات_ينتيتي": "bcb.odata.framework.ODataEntity",
    "بكب_وداتا_فراميورك_O_بيانات_ينتيتي_ضبط": "bcb.odata.framework.ODataEntitySet",
    "بكب_وداتا_فراميورك_O_بيانات_ينتيتي_ضبط_ديسكريب": "bcb.odata.framework.ODataEntitySet.describe",
    "بكب_وداتا_فراميورك_O_بيانات_ينتيتي_ضبط_ميتا": "bcb.odata.framework.ODataEntitySetMeta",
    "بكب_وداتا_فراميورك_نص_أنواع": "bcb.odata.framework.str_types",
    "بكب_يكسيبتيونس_BCB_خطأ": "bcb.exceptions.BCBError",
    "بكب_يكسيبتيونس_BCB_معدل_حد_خطأ": "bcb.exceptions.BCBRateLimitError",
    "بكب_يكسيبتيونس_O_بيانات_خطأ": "bcb.exceptions.ODataError",
    "بكب_يكسيبتيونس_SGS_خطأ": "bcb.exceptions.SGSError",
    "بكب_يكسيبتيونس_بكبابي_خطأ": "bcb.exceptions.BCBAPIError",
    "بكب_يكسيبتيونس_بكبابي_سيرفير_خطأ": "bcb.exceptions.BCBAPIServerError",
    "بكب_يكسيبتيونس_بكبابي_نوت_فاوند_خطأ": "bcb.exceptions.BCBAPINotFoundError",
    "بكب_يكسيبتيونس_كورينسي_نوت_فاوند_خطأ": "bcb.exceptions.CurrencyNotFoundError",
}

PYTHON_BCB_CONSTS = {
    "بكب_هتب_افتراضي_مهلة": "bcb.http.DEFAULT_TIMEOUT",
    "بكب_وداتا_ابي_PTAX_BASE_URL": "bcb.odata.api.PTAX.BASE_URL",
    "بكب_وداتا_ابي_SPI_BASE_URL": "bcb.odata.api.SPI.BASE_URL",
    "بكب_وداتا_ابي_بوستوس_اتينديمينتو_كوريسبوندينتيس_بور_ينستيتويكاو_فينانسيرا_BASE_URL": "bcb.odata.api.PostosAtendimentoCorrespondentesPorInstituicaoFinanceira.BASE_URL",
    "بكب_وداتا_ابي_بوستوس_اتينديمينتو_كوريسبوندينتيس_بور_ينستيتويكاو_فينانسيرا_سيرفيك_KEY": "bcb.odata.api.PostosAtendimentoCorrespondentesPorInstituicaoFinanceira.SERVICE_KEY",
    "بكب_وداتا_ابي_بوستوس_اتينديمينتو_يليترونيكو_بور_ينستيتويكاو_فينانسيرا_BASE_URL": "bcb.odata.api.PostosAtendimentoEletronicoPorInstituicaoFinanceira.BASE_URL",
    "بكب_وداتا_ابي_بوستوس_اتينديمينتو_يليترونيكو_بور_ينستيتويكاو_فينانسيرا_سيرفيك_KEY": "bcb.odata.api.PostosAtendimentoEletronicoPorInstituicaoFinanceira.SERVICE_KEY",
    "بكب_وداتا_ابي_تاريفاس_بانكارياس_بور_سيرفيكو_BASE_URL": "bcb.odata.api.TarifasBancariasPorServico.BASE_URL",
    "بكب_وداتا_ابي_تاريفاس_بانكارياس_بور_سيرفيكو_سيرفيك_KEY": "bcb.odata.api.TarifasBancariasPorServico.SERVICE_KEY",
    "بكب_وداتا_ابي_تاريفاس_بانكارياس_بور_ينستيتويكاو_فينانسيرا_BASE_URL": "bcb.odata.api.TarifasBancariasPorInstituicaoFinanceira.BASE_URL",
    "بكب_وداتا_ابي_تاريفاس_بانكارياس_بور_ينستيتويكاو_فينانسيرا_سيرفيك_KEY": "bcb.odata.api.TarifasBancariasPorInstituicaoFinanceira.SERVICE_KEY",
    "بكب_وداتا_ابي_تاكسا_جوروس_BASE_URL": "bcb.odata.api.TaxaJuros.BASE_URL",
    "بكب_وداتا_ابي_دينهيرو_سيركولاكاو_BASE_URL": "bcb.odata.api.DinheiroCirculacao.BASE_URL",
    "بكب_وداتا_ابي_دينهيرو_سيركولاكاو_سيرفيك_KEY": "bcb.odata.api.DinheiroCirculacao.SERVICE_KEY",
    "بكب_وداتا_ابي_ميركادو_يموبيلياريو_BASE_URL": "bcb.odata.api.MercadoImobiliario.BASE_URL",
    "بكب_وداتا_ابي_وليندا_BASE_URL": "bcb.odata.api.OLINDA_BASE_URL",
    "بكب_وداتا_ابي_يستاتيستيكاس_STR_BASE_URL": "bcb.odata.api.EstatisticasSTR.BASE_URL",
    "بكب_وداتا_ابي_يستاتيستيكاس_STR_سيرفيك_KEY": "bcb.odata.api.EstatisticasSTR.SERVICE_KEY",
    "بكب_وداتا_ابي_يفداتا_BASE_URL": "bcb.odata.api.IFDATA.BASE_URL",
    "بكب_وداتا_ابي_يكسبيكتاتيفاس_BASE_URL": "bcb.odata.api.Expectativas.BASE_URL",
}

IMPORT_MODULES = ['bcb', 'bcb.currency', 'bcb.exceptions', 'bcb.http', 'bcb.odata.api', 'bcb.odata.framework', 'bcb.sgs', 'bcb.sgs.regional_economy', 'bcb.utils']
IMPORT_CHECK = r"(?<![\w.])(?:bcb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_BCB_HELP = [
    "# python_bcb - مكتبة bcb للغة APL",
]

_PYTHON_BCB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_bcb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_BCB_CONSTS:
        return PYTHON_BCB_CONSTS[word]
    if word in PYTHON_BCB_FUNCS:
        return PYTHON_BCB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_BCB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_BCB_TOKEN.sub(_python_bcb_replace, text)
