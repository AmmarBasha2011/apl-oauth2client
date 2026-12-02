"""مولّد تلقائياً — مكتبة oauth2client لـ APL.

عميل OAuth2.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oauth2client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OAUTH2CLIENT_FUNCS = {
    "أوث2_كلاينت_ترانسبورت_جلب_مخزّن_هتب": "oauth2client.transport.get_cached_http",
    "أوث2_كلاينت_ترانسبورت_جلب_هتب_وبجيكت": "oauth2client.transport.get_http_object",
    "أوث2_كلاينت_ترانسبورت_ريكويست": "oauth2client.transport.request",
    "أوث2_كلاينت_ترانسبورت_كلين_هيديرس": "oauth2client.transport.clean_headers",
    "أوث2_كلاينت_ترانسبورت_ميموري_ذاكرة_مؤقتة": "oauth2client.transport.MemoryCache",
    "أوث2_كلاينت_ترانسبورت_ميموري_ذاكرة_مؤقتة_احذف": "oauth2client.transport.MemoryCache.delete",
    "أوث2_كلاينت_ترانسبورت_ميموري_ذاكرة_مؤقتة_جلب": "oauth2client.transport.MemoryCache.get",
    "أوث2_كلاينت_ترانسبورت_ميموري_ذاكرة_مؤقتة_ضبط": "oauth2client.transport.MemoryCache.set",
    "أوث2_كلاينت_ترانسبورت_وراب_هتب_فور_اوث": "oauth2client.transport.wrap_http_for_auth",
    "أوث2_كلاينت_ترانسبورت_وراب_هتب_فور_جوت_اكسيس": "oauth2client.transport.wrap_http_for_jwt_access",
    "أوث2_كلاينت_تولس_شغّل_فلو": "oauth2client.tools.run_flow",
    "أوث2_كلاينت_تولس_كلينت_ريديريكت_سيرفير": "oauth2client.tools.ClientRedirectServer",
    "أوث2_كلاينت_تولس_كلينت_ريديريكت_هاندلير": "oauth2client.tools.ClientRedirectHandler",
    "أوث2_كلاينت_تولس_كلينت_ريديريكت_هاندلير_دو_GET": "oauth2client.tools.ClientRedirectHandler.do_GET",
    "أوث2_كلاينت_تولس_كلينت_ريديريكت_هاندلير_سجل_ميساج": "oauth2client.tools.ClientRedirectHandler.log_message",
    "أوث2_كلاينت_تولس_ميساج_يف_ميسينج": "oauth2client.tools.message_if_missing",
    "أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس": "oauth2client.service_account.ServiceAccountCredentials",
    "أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_إنشاء_ديليجاتيد": "oauth2client.service_account.ServiceAccountCredentials.create_delegated",
    "أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_إنشاء_سكوبيد": "oauth2client.service_account.ServiceAccountCredentials.create_scoped",
    "أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_إنشاء_سكوبيد_ريكويريد": "oauth2client.service_account.ServiceAccountCredentials.create_scoped_required",
    "أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_إنشاء_ويث_كليمس": "oauth2client.service_account.ServiceAccountCredentials.create_with_claims",
    "أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_سيجن_بلوب": "oauth2client.service_account.ServiceAccountCredentials.sign_blob",
    "أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_فروم_ب_12_كيفيل": "oauth2client.service_account.ServiceAccountCredentials.from_p12_keyfile",
    "أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_فروم_ب_12_كيفيل_بوفير": "oauth2client.service_account.ServiceAccountCredentials.from_p12_keyfile_buffer",
    "أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_فروم_جسون": "oauth2client.service_account.ServiceAccountCredentials.from_json",
    "أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_فروم_جسون_كيفيل_اسم": "oauth2client.service_account.ServiceAccountCredentials.from_json_keyfile_name",
    "أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_فروم_جسون_كيفيل_قاموس": "oauth2client.service_account.ServiceAccountCredentials.from_json_keyfile_dict",
    "أوث2_كلاينت_كريبت_اب_يدينتيتي_خطأ": "oauth2client.crypt.AppIdentityError",
    "أوث2_كلاينت_كريبت_فيريفي_سيجنيد_جوت_ويث_سيرتس": "oauth2client.crypt.verify_signed_jwt_with_certs",
    "أوث2_كلاينت_كريبت_ماك_سيجنيد_جوت": "oauth2client.crypt.make_signed_jwt",
    "أوث2_كلاينت_كلينت_O_اوث_2_ديفيك_كود_خطأ": "oauth2client.client.OAuth2DeviceCodeError",
    "أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس": "oauth2client.client.OAuth2Credentials",
    "أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_ابلي": "oauth2client.client.OAuth2Credentials.apply",
    "أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_اوثوريز": "oauth2client.client.OAuth2Credentials.authorize",
    "أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_جلب_اكسيس_توكين": "oauth2client.client.OAuth2Credentials.get_access_token",
    "أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_ريتريف_سكوبيس": "oauth2client.client.OAuth2Credentials.retrieve_scopes",
    "أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_ريفريش": "oauth2client.client.OAuth2Credentials.refresh",
    "أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_ريفوك": "oauth2client.client.OAuth2Credentials.revoke",
    "أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_ضبط_ستور": "oauth2client.client.OAuth2Credentials.set_store",
    "أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_فروم_جسون": "oauth2client.client.OAuth2Credentials.from_json",
    "أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_يملك_سكوبيس": "oauth2client.client.OAuth2Credentials.has_scopes",
    "أوث2_كلاينت_كلينت_O_اوث_2_ويب_سيرفير_فلو": "oauth2client.client.OAuth2WebServerFlow",
    "أوث2_كلاينت_كلينت_O_اوث_2_ويب_سيرفير_فلو_ستيب_1_جلب_اوثوريز_ورل": "oauth2client.client.OAuth2WebServerFlow.step1_get_authorize_url",
    "أوث2_كلاينت_كلينت_O_اوث_2_ويب_سيرفير_فلو_ستيب_1_جلب_ديفيك_اند_وسير_كوديس": "oauth2client.client.OAuth2WebServerFlow.step1_get_device_and_user_codes",
    "أوث2_كلاينت_كلينت_O_اوث_2_ويب_سيرفير_فلو_ستيب_2_يكستشانج": "oauth2client.client.OAuth2WebServerFlow.step2_exchange",
    "أوث2_كلاينت_كلينت_ابليكاتيون_افتراضي_كريدينتيالس_خطأ": "oauth2client.client.ApplicationDefaultCredentialsError",
    "أوث2_كلاينت_كلينت_اسيرتيون_كريدينتيالس": "oauth2client.client.AssertionCredentials",
    "أوث2_كلاينت_كلينت_اسيرتيون_كريدينتيالس_سيجن_بلوب": "oauth2client.client.AssertionCredentials.sign_blob",
    "أوث2_كلاينت_كلينت_اكسيس_توكين_ريفريش_خطأ": "oauth2client.client.AccessTokenRefreshError",
    "أوث2_كلاينت_كلينت_اكسيس_توكين_كريدينتيالس": "oauth2client.client.AccessTokenCredentials",
    "أوث2_كلاينت_كلينت_اكسيس_توكين_كريدينتيالس_خطأ": "oauth2client.client.AccessTokenCredentialsError",
    "أوث2_كلاينت_كلينت_اكسيس_توكين_كريدينتيالس_فروم_جسون": "oauth2client.client.AccessTokenCredentials.from_json",
    "أوث2_كلاينت_كلينت_اكسيس_توكين_معلومات": "oauth2client.client.AccessTokenInfo",
    "أوث2_كلاينت_كلينت_توكين_ريفوك_خطأ": "oauth2client.client.TokenRevokeError",
    "أوث2_كلاينت_كلينت_جوجل_كريدينتيالس": "oauth2client.client.GoogleCredentials",
    "أوث2_كلاينت_كلينت_جوجل_كريدينتيالس_إنشاء_سكوبيد": "oauth2client.client.GoogleCredentials.create_scoped",
    "أوث2_كلاينت_كلينت_جوجل_كريدينتيالس_إنشاء_سكوبيد_ريكويريد": "oauth2client.client.GoogleCredentials.create_scoped_required",
    "أوث2_كلاينت_كلينت_جوجل_كريدينتيالس_جلب_ابليكاتيون_افتراضي": "oauth2client.client.GoogleCredentials.get_application_default",
    "أوث2_كلاينت_كلينت_جوجل_كريدينتيالس_فروم_تدفق": "oauth2client.client.GoogleCredentials.from_stream",
    "أوث2_كلاينت_كلينت_جوجل_كريدينتيالس_فروم_جسون": "oauth2client.client.GoogleCredentials.from_json",
    "أوث2_كلاينت_كلينت_خطأ": "oauth2client.client.Error",
    "أوث2_كلاينت_كلينت_ديفيك_فلو_معلومات": "oauth2client.client.DeviceFlowInfo",
    "أوث2_كلاينت_كلينت_ديفيك_فلو_معلومات_فروم_ريسبونس": "oauth2client.client.DeviceFlowInfo.FromResponse",
    "أوث2_كلاينت_كلينت_ساف_إلى_ويل_كنون_ملف": "oauth2client.client.save_to_well_known_file",
    "أوث2_كلاينت_كلينت_ستوراج": "oauth2client.client.Storage",
    "أوث2_كلاينت_كلينت_ستوراج_احذف": "oauth2client.client.Storage.delete",
    "أوث2_كلاينت_كلينت_ستوراج_اكوير_قفل": "oauth2client.client.Storage.acquire_lock",
    "أوث2_كلاينت_كلينت_ستوراج_بوت": "oauth2client.client.Storage.put",
    "أوث2_كلاينت_كلينت_ستوراج_جلب": "oauth2client.client.Storage.get",
    "أوث2_كلاينت_كلينت_ستوراج_ريليس_قفل": "oauth2client.client.Storage.release_lock",
    "أوث2_كلاينت_كلينت_ستوراج_لوكيد_احذف": "oauth2client.client.Storage.locked_delete",
    "أوث2_كلاينت_كلينت_ستوراج_لوكيد_بوت": "oauth2client.client.Storage.locked_put",
    "أوث2_كلاينت_كلينت_ستوراج_لوكيد_جلب": "oauth2client.client.Storage.locked_get",
    "أوث2_كلاينت_كلينت_سيتينجس": "oauth2client.client.SETTINGS",
    "أوث2_كلاينت_كلينت_فلو": "oauth2client.client.Flow",
    "أوث2_كلاينت_كلينت_فلو_فروم_كلينتسيكريتس": "oauth2client.client.flow_from_clientsecrets",
    "أوث2_كلاينت_كلينت_فلو_يكستشانج_خطأ": "oauth2client.client.FlowExchangeError",
    "أوث2_كلاينت_كلينت_فيريفي_جوت_توكين_خطأ": "oauth2client.client.VerifyJwtTokenError",
    "أوث2_كلاينت_كلينت_فيريفي_يد_توكين": "oauth2client.client.verify_id_token",
    "أوث2_كلاينت_كلينت_كريبتو_ونافيلابل_خطأ": "oauth2client.client.CryptoUnavailableError",
    "أوث2_كلاينت_كلينت_كريدينتيالس": "oauth2client.client.Credentials",
    "أوث2_كلاينت_كلينت_كريدينتيالس_إلى_جسون": "oauth2client.client.Credentials.to_json",
    "أوث2_كلاينت_كلينت_كريدينتيالس_ابلي": "oauth2client.client.Credentials.apply",
    "أوث2_كلاينت_كلينت_كريدينتيالس_اوثوريز": "oauth2client.client.Credentials.authorize",
    "أوث2_كلاينت_كلينت_كريدينتيالس_جديد_فروم_جسون": "oauth2client.client.Credentials.new_from_json",
    "أوث2_كلاينت_كلينت_كريدينتيالس_ريفريش": "oauth2client.client.Credentials.refresh",
    "أوث2_كلاينت_كلينت_كريدينتيالس_ريفوك": "oauth2client.client.Credentials.revoke",
    "أوث2_كلاينت_كلينت_كريدينتيالس_فروم_جسون": "oauth2client.client.Credentials.from_json",
    "أوث2_كلاينت_كلينت_كريدينتيالس_فروم_كلينتسيكريتس_اند_كود": "oauth2client.client.credentials_from_clientsecrets_and_code",
    "أوث2_كلاينت_كلينت_كريدينتيالس_فروم_كود": "oauth2client.client.credentials_from_code",
    "أوث2_كلاينت_كلينت_نون_اسي_هيدير_خطأ": "oauth2client.client.NonAsciiHeaderError",
    "أوث2_كلاينت_كلينت_هتب_اكسيس_توكين_ريفريش_خطأ": "oauth2client.client.HttpAccessTokenRefreshError",
    "أوث2_كلاينت_كلينت_ونكنون_كلينت_سيكريتس_فلو_خطأ": "oauth2client.client.UnknownClientSecretsFlowError",
    "أوث2_كلاينت_كلينتسيكريتس_حمّل": "oauth2client.clientsecrets.load",
    "أوث2_كلاينت_كلينتسيكريتس_خطأ": "oauth2client.clientsecrets.Error",
    "أوث2_كلاينت_كلينتسيكريتس_لودس": "oauth2client.clientsecrets.loads",
    "أوث2_كلاينت_كلينتسيكريتس_لودفيل": "oauth2client.clientsecrets.loadfile",
    "أوث2_كلاينت_كلينتسيكريتس_ينفاليد_كلينت_سيكريتس_خطأ": "oauth2client.clientsecrets.InvalidClientSecretsError",
    "أوث2_كلاينت_كونتريب_جك_اب_اسيرتيون_كريدينتيالس": "oauth2client.contrib.gce.AppAssertionCredentials",
    "أوث2_كلاينت_كونتريب_جك_اب_اسيرتيون_كريدينتيالس_إلى_جسون": "oauth2client.contrib.gce.AppAssertionCredentials.to_json",
    "أوث2_كلاينت_كونتريب_جك_اب_اسيرتيون_كريدينتيالس_إنشاء_سكوبيد_ريكويريد": "oauth2client.contrib.gce.AppAssertionCredentials.create_scoped_required",
    "أوث2_كلاينت_كونتريب_جك_اب_اسيرتيون_كريدينتيالس_ريتريف_سكوبيس": "oauth2client.contrib.gce.AppAssertionCredentials.retrieve_scopes",
    "أوث2_كلاينت_كونتريب_جك_اب_اسيرتيون_كريدينتيالس_سيجن_بلوب": "oauth2client.contrib.gce.AppAssertionCredentials.sign_blob",
    "أوث2_كلاينت_كونتريب_جك_اب_اسيرتيون_كريدينتيالس_فروم_جسون": "oauth2client.contrib.gce.AppAssertionCredentials.from_json",
    "أوث2_كلاينت_كونتريب_ديفشيل_خطأ": "oauth2client.contrib.devshell.Error",
    "أوث2_كلاينت_كونتريب_ديفشيل_ديفشيل_كريدينتيالس": "oauth2client.contrib.devshell.DevshellCredentials",
    "أوث2_كلاينت_كونتريب_ديفشيل_ديفشيل_كريدينتيالس_فروم_جسون": "oauth2client.contrib.devshell.DevshellCredentials.from_json",
    "أوث2_كلاينت_كونتريب_ديفشيل_كريدينتيال_معلومات_ريسبونس": "oauth2client.contrib.devshell.CredentialInfoResponse",
    "أوث2_كلاينت_كونتريب_ديفشيل_كومونيكاتيون_خطأ": "oauth2client.contrib.devshell.CommunicationError",
    "أوث2_كلاينت_كونتريب_ديفشيل_نو_ديفشيل_سيرفير": "oauth2client.contrib.devshell.NoDevshellServer",
    "أوث2_كلاينت_كونتريب_ديكتيوناري_ستوراج_ديكتيوناري_ستوراج": "oauth2client.contrib.dictionary_storage.DictionaryStorage",
    "أوث2_كلاينت_كونتريب_ديكتيوناري_ستوراج_ديكتيوناري_ستوراج_لوكيد_احذف": "oauth2client.contrib.dictionary_storage.DictionaryStorage.locked_delete",
    "أوث2_كلاينت_كونتريب_ديكتيوناري_ستوراج_ديكتيوناري_ستوراج_لوكيد_بوت": "oauth2client.contrib.dictionary_storage.DictionaryStorage.locked_put",
    "أوث2_كلاينت_كونتريب_ديكتيوناري_ستوراج_ديكتيوناري_ستوراج_لوكيد_جلب": "oauth2client.contrib.dictionary_storage.DictionaryStorage.locked_get",
    "أوث2_كلاينت_كونتريب_سقلالتشيمي_ستوراج": "oauth2client.contrib.sqlalchemy.Storage",
    "أوث2_كلاينت_كونتريب_سقلالتشيمي_ستوراج_لوكيد_احذف": "oauth2client.contrib.sqlalchemy.Storage.locked_delete",
    "أوث2_كلاينت_كونتريب_سقلالتشيمي_ستوراج_لوكيد_بوت": "oauth2client.contrib.sqlalchemy.Storage.locked_put",
    "أوث2_كلاينت_كونتريب_سقلالتشيمي_ستوراج_لوكيد_جلب": "oauth2client.contrib.sqlalchemy.Storage.locked_get",
    "أوث2_كلاينت_كونتريب_سقلالتشيمي_كريدينتيالس_نوع": "oauth2client.contrib.sqlalchemy.CredentialsType",
    "أوث2_كلاينت_كونتريب_كسرفوتيل_جينيرات_توكين": "oauth2client.contrib.xsrfutil.generate_token",
    "أوث2_كلاينت_كونتريب_كسرفوتيل_فاليدات_توكين": "oauth2client.contrib.xsrfutil.validate_token",
    "أوث2_كلاينت_كونتريب_كيرينج_ستوراج_ستوراج": "oauth2client.contrib.keyring_storage.Storage",
    "أوث2_كلاينت_كونتريب_كيرينج_ستوراج_ستوراج_لوكيد_احذف": "oauth2client.contrib.keyring_storage.Storage.locked_delete",
    "أوث2_كلاينت_كونتريب_كيرينج_ستوراج_ستوراج_لوكيد_بوت": "oauth2client.contrib.keyring_storage.Storage.locked_put",
    "أوث2_كلاينت_كونتريب_كيرينج_ستوراج_ستوراج_لوكيد_جلب": "oauth2client.contrib.keyring_storage.Storage.locked_get",
    "أوث2_كلاينت_ملف_ستوراج": "oauth2client.file.Storage",
    "أوث2_كلاينت_ملف_ستوراج_لوكيد_احذف": "oauth2client.file.Storage.locked_delete",
    "أوث2_كلاينت_ملف_ستوراج_لوكيد_بوت": "oauth2client.file.Storage.locked_put",
    "أوث2_كلاينت_ملف_ستوراج_لوكيد_جلب": "oauth2client.file.Storage.locked_get",
}

OAUTH2CLIENT_CONSTS = {
    "أوث2_كلاينت_جوجل_AUTH_URI": "oauth2client.GOOGLE_AUTH_URI",
    "أوث2_كلاينت_جوجل_TOKEN_INFO_URI": "oauth2client.GOOGLE_TOKEN_INFO_URI",
    "أوث2_كلاينت_جوجل_TOKEN_URI": "oauth2client.GOOGLE_TOKEN_URI",
    "أوث2_كلاينت_جوجل_ديفيك_URI": "oauth2client.GOOGLE_DEVICE_URI",
    "أوث2_كلاينت_جوجل_ريفوك_URI": "oauth2client.GOOGLE_REVOKE_URI",
    "أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_MAX_TOKEN_ليفيتيم_SECS": "oauth2client.service_account.ServiceAccountCredentials.MAX_TOKEN_LIFETIME_SECS",
    "أوث2_كلاينت_كريبت_AUTH_TOKEN_ليفيتيم_SECS": "oauth2client.crypt.AUTH_TOKEN_LIFETIME_SECS",
    "أوث2_كلاينت_كريبت_CLOCK_SKEW_SECS": "oauth2client.crypt.CLOCK_SKEW_SECS",
    "أوث2_كلاينت_كريبت_MAX_TOKEN_ليفيتيم_SECS": "oauth2client.crypt.MAX_TOKEN_LIFETIME_SECS",
    "أوث2_كلاينت_كلينت_ADC_HELP_MSG": "oauth2client.client.ADC_HELP_MSG",
    "أوث2_كلاينت_كلينت_GCE_ميتاداتا_مهلة": "oauth2client.client.GCE_METADATA_TIMEOUT",
    "أوث2_كلاينت_كلينت_HAS_كريبتو": "oauth2client.client.HAS_CRYPTO",
    "أوث2_كلاينت_كلينت_HAS_وبينسل": "oauth2client.client.HAS_OPENSSL",
    "أوث2_كلاينت_كلينت_ID_TOKEN_فيريفيكاتون_CERTS": "oauth2client.client.ID_TOKEN_VERIFICATON_CERTS",
    "أوث2_كلاينت_كلينت_ID_TOKEN_فيريفيكاتيون_CERTS": "oauth2client.client.ID_TOKEN_VERIFICATION_CERTS",
    "أوث2_كلاينت_كلينت_NO_GCE_CHECK": "oauth2client.client.NO_GCE_CHECK",
    "أوث2_كلاينت_كلينت_OOB_رد_نداء_URN": "oauth2client.client.OOB_CALLBACK_URN",
    "أوث2_كلاينت_كلينت_افتراضي_ENV_NAME": "oauth2client.client.DEFAULT_ENV_NAME",
    "أوث2_كلاينت_كلينت_اوثوريزيد_USER": "oauth2client.client.AUTHORIZED_USER",
    "أوث2_كلاينت_كلينت_جوجل_ابليكاتيون_كريدينتيالس": "oauth2client.client.GOOGLE_APPLICATION_CREDENTIALS",
    "أوث2_كلاينت_كلينت_سيرفيك_اكاونت": "oauth2client.client.SERVICE_ACCOUNT",
    "أوث2_كلاينت_كلينت_يكسبيري_فورمات": "oauth2client.client.EXPIRY_FORMAT",
    "أوث2_كلاينت_كلينتسيكريتس_TYPE_WEB": "oauth2client.clientsecrets.TYPE_WEB",
    "أوث2_كلاينت_كلينتسيكريتس_TYPE_ينستاليد": "oauth2client.clientsecrets.TYPE_INSTALLED",
    "أوث2_كلاينت_كونتريب_ديفشيل_ديفشيل_ENV": "oauth2client.contrib.devshell.DEVSHELL_ENV",
    "أوث2_كلاينت_كونتريب_ديفشيل_كريدينتيال_INFO_ريكويست_JSON": "oauth2client.contrib.devshell.CREDENTIAL_INFO_REQUEST_JSON",
    "أوث2_كلاينت_كونتريب_كسرفوتيل_افتراضي_مهلة_SECS": "oauth2client.contrib.xsrfutil.DEFAULT_TIMEOUT_SECS",
    "أوث2_كلاينت_كونتريب_كسرفوتيل_ديليميتير": "oauth2client.contrib.xsrfutil.DELIMITER",
}

IMPORT_MODULES = ['oauth2client', 'oauth2client.client', 'oauth2client.clientsecrets', 'oauth2client.contrib.devshell', 'oauth2client.contrib.dictionary_storage', 'oauth2client.contrib.gce', 'oauth2client.contrib.keyring_storage', 'oauth2client.contrib.sqlalchemy', 'oauth2client.contrib.xsrfutil', 'oauth2client.crypt', 'oauth2client.file', 'oauth2client.service_account', 'oauth2client.tools', 'oauth2client.transport']
IMPORT_CHECK = r"(?<![\w.])(?:oauth2client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OAUTH2CLIENT_HELP = [
    "# oauth2client - عميل OAuth2",
]

_OAUTH2CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oauth2client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OAUTH2CLIENT_CONSTS:
        return OAUTH2CLIENT_CONSTS[word]
    if word in OAUTH2CLIENT_FUNCS:
        return OAUTH2CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OAUTH2CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OAUTH2CLIENT_TOKEN.sub(_oauth2client_replace, text)
