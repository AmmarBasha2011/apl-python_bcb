Last updated: 2026-12-06

# مكتبة python_bcb للغة APL

مكتبة bcb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bcb`.

## التثبيت

```
عمار مكتبة تحميل python_bcb
```

أو من داخل مشروعك:

```apl
استورد bcb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bcb`، فلازم تكون متسطبة:

```
pip install python-bcb
```

## الكلمات اللي بتضيفها

**117 عنصراً عربياً** (الدوال: 97، الثوابت: 20).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بكب_سجس_SGS_كود` | `bcb.sgs.SGSCode` | دالة |
| `بكب_سجس_SGS_كود_فروم_كود` | `bcb.sgs.SGSCode.from_code` | دالة |
| `بكب_سجس_SGS_كود_فروم_ناميد` | `bcb.sgs.SGSCode.from_named` | دالة |
| `بكب_سجس_اسينك_جلب` | `bcb.sgs.async_get` | دالة |
| `بكب_سجس_اسينك_جلب_جسون` | `bcb.sgs.async_get_json` | دالة |
| `بكب_سجس_جلب` | `bcb.sgs.get` | دالة |
| `بكب_سجس_جلب_جسون` | `bcb.sgs.get_json` | دالة |
| `بكب_سجس_ريجيونال_يكونومي_جلب_نون_بيرفورمينج_لونس` | `bcb.sgs.regional_economy.get_non_performing_loans` | دالة |
| `بكب_سجس_ريجيونال_يكونومي_جلب_نون_بيرفورمينج_لونس_كوديس` | `bcb.sgs.regional_economy.get_non_performing_loans_codes` | دالة |
| `بكب_كورينسي_اسينك_جلب` | `bcb.currency.async_get` | دالة |
| `بكب_كورينسي_امسح_ذاكرة_مؤقتة` | `bcb.currency.clear_cache` | دالة |
| `بكب_كورينسي_جلب` | `bcb.currency.get` | دالة |
| `بكب_كورينسي_جلب_كورينسي_قائمة` | `bcb.currency.get_currency_list` | دالة |
| `بكب_هتب_أغلق_اسينك_كلينت` | `bcb.http.close_async_client` | دالة |
| `بكب_هتب_اكلوس_اسينك_كلينت` | `bcb.http.aclose_async_client` | دالة |
| `بكب_هتب_جلب_اسينك_كلينت` | `bcb.http.get_async_client` | دالة |
| `بكب_هتب_جلب_كلينت` | `bcb.http.get_client` | دالة |
| `بكب_هتب_ريس_فور_ريكويست_خطأ` | `bcb.http.raise_for_request_error` | دالة |
| `بكب_هتب_ريس_فور_ستاتوس` | `bcb.http.raise_for_status` | دالة |
| `بكب_هتب_مهلة_كوارجس` | `bcb.http.timeout_kwargs` | دالة |
| `بكب_هتب_ويث_إعادة_محاولة` | `bcb.http.with_retry` | دالة |
| `بكب_وتيلس_تاريخ` | `bcb.utils.Date` | دالة |
| `بكب_وتيلس_تاريخ_فورمات` | `bcb.utils.Date.format` | دالة |
| `بكب_وداتا_ابي_O_بيانات_API` | `bcb.odata.api.ODataAPI` | دالة |
| `بكب_وداتا_ابي_PTAX` | `bcb.odata.api.PTAX` | دالة |
| `بكب_وداتا_ابي_SPI` | `bcb.odata.api.SPI` | دالة |
| `بكب_وداتا_ابي_أساس_O_بيانات_API` | `bcb.odata.api.BaseODataAPI` | دالة |
| `بكب_وداتا_ابي_أساس_O_بيانات_API_جلب_يندبوينت` | `bcb.odata.api.BaseODataAPI.get_endpoint` | دالة |
| `بكب_وداتا_ابي_أساس_O_بيانات_API_ديسكريب` | `bcb.odata.api.BaseODataAPI.describe` | دالة |
| `بكب_وداتا_ابي_بوستوس_اتينديمينتو_كوريسبوندينتيس_بور_ينستيتويكاو_فينانسيرا` | `bcb.odata.api.PostosAtendimentoCorrespondentesPorInstituicaoFinanceira` | دالة |
| `بكب_وداتا_ابي_بوستوس_اتينديمينتو_يليترونيكو_بور_ينستيتويكاو_فينانسيرا` | `bcb.odata.api.PostosAtendimentoEletronicoPorInstituicaoFinanceira` | دالة |
| `بكب_وداتا_ابي_تاريفاس_بانكارياس_بور_سيرفيكو` | `bcb.odata.api.TarifasBancariasPorServico` | دالة |
| `بكب_وداتا_ابي_تاريفاس_بانكارياس_بور_ينستيتويكاو_فينانسيرا` | `bcb.odata.api.TarifasBancariasPorInstituicaoFinanceira` | دالة |
| `بكب_وداتا_ابي_تاكسا_جوروس` | `bcb.odata.api.TaxaJuros` | دالة |
| `بكب_وداتا_ابي_دينهيرو_سيركولاكاو` | `bcb.odata.api.DinheiroCirculacao` | دالة |
| `بكب_وداتا_ابي_ميركادو_يموبيلياريو` | `bcb.odata.api.MercadoImobiliario` | دالة |
| `بكب_وداتا_ابي_يستاتيستيكاس_STR` | `bcb.odata.api.EstatisticasSTR` | دالة |
| `بكب_وداتا_ابي_يفداتا` | `bcb.odata.api.IFDATA` | دالة |
| `بكب_وداتا_ابي_يكسبيكتاتيفاس` | `bcb.odata.api.Expectativas` | دالة |
| `بكب_وداتا_ابي_يندبوينت` | `bcb.odata.api.Endpoint` | دالة |
| `بكب_وداتا_ابي_يندبوينت_اسينك_جلب` | `bcb.odata.api.Endpoint.async_get` | دالة |
| `بكب_وداتا_ابي_يندبوينت_اسينك_كويري` | `bcb.odata.api.Endpoint.async_query` | دالة |
| `بكب_وداتا_ابي_يندبوينت_جلب` | `bcb.odata.api.Endpoint.get` | دالة |
| `بكب_وداتا_ابي_يندبوينت_كويري` | `bcb.odata.api.Endpoint.query` | دالة |
| `بكب_وداتا_ابي_يندبوينت_كويري_2` | `bcb.odata.api.EndpointQuery` | دالة |
| `بكب_وداتا_ابي_يندبوينت_كويري_اسينك_كوليكت` | `bcb.odata.api.EndpointQuery.async_collect` | دالة |
| `بكب_وداتا_ابي_يندبوينت_كويري_كوليكت` | `bcb.odata.api.EndpointQuery.collect` | دالة |
| `بكب_وداتا_ابي_يندبوينت_ميتا` | `bcb.odata.api.EndpointMeta` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_باراميتير` | `bcb.odata.framework.ODataParameter` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_باراميتير_فورمات` | `bcb.odata.framework.ODataParameter.format` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_بروبيرتي` | `bcb.odata.framework.ODataProperty` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_بروبيرتي_اسك` | `bcb.odata.framework.ODataProperty.asc` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_بروبيرتي_ديسك` | `bcb.odata.framework.ODataProperty.desc` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_بروبيرتي_صفّي` | `bcb.odata.framework.ODataPropertyFilter` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_بروبيرتي_صفّي_ستاتيمينت` | `bcb.odata.framework.ODataPropertyFilter.statement` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_بروبيرتي_وردير_حسب` | `bcb.odata.framework.ODataPropertyOrderBy` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_سيرفيك` | `bcb.odata.framework.ODataService` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_سيرفيك_ديسكريب` | `bcb.odata.framework.ODataService.describe` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_سيرفيك_كويري` | `bcb.odata.framework.ODataService.query` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_صفّي_يكسبريسيون` | `bcb.odata.framework.ODataFilterExpression` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_صفّي_يكسبريسيون_ستاتيمينت` | `bcb.odata.framework.ODataFilterExpression.statement` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_فونكتيون` | `bcb.odata.framework.ODataFunction` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_فونكتيون_يمبورت` | `bcb.odata.framework.ODataFunctionImport` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_فونكتيون_يمبورت_ديسكريب` | `bcb.odata.framework.ODataFunctionImport.describe` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كومبينيد_صفّي` | `bcb.odata.framework.ODataCombinedFilter` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كومبينيد_صفّي_ستاتيمينت` | `bcb.odata.framework.ODataCombinedFilter.statement` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري` | `bcb.odata.framework.ODataQuery` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_اسينك_كوليكت` | `bcb.odata.framework.ODataQuery.async_collect` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_اسينك_نص` | `bcb.odata.framework.ODataQuery.async_text` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_باراميتيرس` | `bcb.odata.framework.ODataQuery.parameters` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_حد` | `bcb.odata.framework.ODataQuery.limit` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_راو` | `bcb.odata.framework.ODataQuery.raw` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_ريسيت` | `bcb.odata.framework.ODataQuery.reset` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_سكيب` | `bcb.odata.framework.ODataQuery.skip` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_سيليكت` | `bcb.odata.framework.ODataQuery.select` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_شو` | `bcb.odata.framework.ODataQuery.show` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_صفّي` | `bcb.odata.framework.ODataQuery.filter` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_فورمات` | `bcb.odata.framework.ODataQuery.format` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_كوليكت` | `bcb.odata.framework.ODataQuery.collect` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_نص` | `bcb.odata.framework.ODataQuery.text` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_وداتا_ورل` | `bcb.odata.framework.ODataQuery.odata_url` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_كويري_ورديربي` | `bcb.odata.framework.ODataQuery.orderby` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_ميتاداتا` | `bcb.odata.framework.ODataMetadata` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_نهاية_بوينت` | `bcb.odata.framework.ODataEndPoint` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_ينتيتي` | `bcb.odata.framework.ODataEntity` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_ينتيتي_ضبط` | `bcb.odata.framework.ODataEntitySet` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_ينتيتي_ضبط_ديسكريب` | `bcb.odata.framework.ODataEntitySet.describe` | دالة |
| `بكب_وداتا_فراميورك_O_بيانات_ينتيتي_ضبط_ميتا` | `bcb.odata.framework.ODataEntitySetMeta` | دالة |
| `بكب_وداتا_فراميورك_نص_أنواع` | `bcb.odata.framework.str_types` | دالة |
| `بكب_يكسيبتيونس_BCB_خطأ` | `bcb.exceptions.BCBError` | دالة |
| `بكب_يكسيبتيونس_BCB_معدل_حد_خطأ` | `bcb.exceptions.BCBRateLimitError` | دالة |
| `بكب_يكسيبتيونس_O_بيانات_خطأ` | `bcb.exceptions.ODataError` | دالة |
| `بكب_يكسيبتيونس_SGS_خطأ` | `bcb.exceptions.SGSError` | دالة |
| `بكب_يكسيبتيونس_بكبابي_خطأ` | `bcb.exceptions.BCBAPIError` | دالة |
| `بكب_يكسيبتيونس_بكبابي_سيرفير_خطأ` | `bcb.exceptions.BCBAPIServerError` | دالة |
| `بكب_يكسيبتيونس_بكبابي_نوت_فاوند_خطأ` | `bcb.exceptions.BCBAPINotFoundError` | دالة |
| `بكب_يكسيبتيونس_كورينسي_نوت_فاوند_خطأ` | `bcb.exceptions.CurrencyNotFoundError` | دالة |
| `بكب_هتب_افتراضي_مهلة` | `bcb.http.DEFAULT_TIMEOUT` | ثابت |
| `بكب_وداتا_ابي_PTAX_BASE_URL` | `bcb.odata.api.PTAX.BASE_URL` | ثابت |
| `بكب_وداتا_ابي_SPI_BASE_URL` | `bcb.odata.api.SPI.BASE_URL` | ثابت |
| `بكب_وداتا_ابي_بوستوس_اتينديمينتو_كوريسبوندينتيس_بور_ينستيتويكاو_فينانسيرا_BASE_URL` | `bcb.odata.api.PostosAtendimentoCorrespondentesPorInstituicaoFinanceira.BASE_URL` | ثابت |
| `بكب_وداتا_ابي_بوستوس_اتينديمينتو_كوريسبوندينتيس_بور_ينستيتويكاو_فينانسيرا_سيرفيك_KEY` | `bcb.odata.api.PostosAtendimentoCorrespondentesPorInstituicaoFinanceira.SERVICE_KEY` | ثابت |
| `بكب_وداتا_ابي_بوستوس_اتينديمينتو_يليترونيكو_بور_ينستيتويكاو_فينانسيرا_BASE_URL` | `bcb.odata.api.PostosAtendimentoEletronicoPorInstituicaoFinanceira.BASE_URL` | ثابت |
| `بكب_وداتا_ابي_بوستوس_اتينديمينتو_يليترونيكو_بور_ينستيتويكاو_فينانسيرا_سيرفيك_KEY` | `bcb.odata.api.PostosAtendimentoEletronicoPorInstituicaoFinanceira.SERVICE_KEY` | ثابت |
| `بكب_وداتا_ابي_تاريفاس_بانكارياس_بور_سيرفيكو_BASE_URL` | `bcb.odata.api.TarifasBancariasPorServico.BASE_URL` | ثابت |
| `بكب_وداتا_ابي_تاريفاس_بانكارياس_بور_سيرفيكو_سيرفيك_KEY` | `bcb.odata.api.TarifasBancariasPorServico.SERVICE_KEY` | ثابت |
| `بكب_وداتا_ابي_تاريفاس_بانكارياس_بور_ينستيتويكاو_فينانسيرا_BASE_URL` | `bcb.odata.api.TarifasBancariasPorInstituicaoFinanceira.BASE_URL` | ثابت |
| `بكب_وداتا_ابي_تاريفاس_بانكارياس_بور_ينستيتويكاو_فينانسيرا_سيرفيك_KEY` | `bcb.odata.api.TarifasBancariasPorInstituicaoFinanceira.SERVICE_KEY` | ثابت |
| `بكب_وداتا_ابي_تاكسا_جوروس_BASE_URL` | `bcb.odata.api.TaxaJuros.BASE_URL` | ثابت |
| `بكب_وداتا_ابي_دينهيرو_سيركولاكاو_BASE_URL` | `bcb.odata.api.DinheiroCirculacao.BASE_URL` | ثابت |
| `بكب_وداتا_ابي_دينهيرو_سيركولاكاو_سيرفيك_KEY` | `bcb.odata.api.DinheiroCirculacao.SERVICE_KEY` | ثابت |
| `بكب_وداتا_ابي_ميركادو_يموبيلياريو_BASE_URL` | `bcb.odata.api.MercadoImobiliario.BASE_URL` | ثابت |
| `بكب_وداتا_ابي_وليندا_BASE_URL` | `bcb.odata.api.OLINDA_BASE_URL` | ثابت |
| `بكب_وداتا_ابي_يستاتيستيكاس_STR_BASE_URL` | `bcb.odata.api.EstatisticasSTR.BASE_URL` | ثابت |
| `بكب_وداتا_ابي_يستاتيستيكاس_STR_سيرفيك_KEY` | `bcb.odata.api.EstatisticasSTR.SERVICE_KEY` | ثابت |
| `بكب_وداتا_ابي_يفداتا_BASE_URL` | `bcb.odata.api.IFDATA.BASE_URL` | ثابت |
| `بكب_وداتا_ابي_يكسبيكتاتيفاس_BASE_URL` | `bcb.odata.api.Expectativas.BASE_URL` | ثابت |
