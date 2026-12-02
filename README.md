# مكتبة oauth2client للغة APL

عميل OAuth2. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oauth2client`.

## التثبيت

```
عمار مكتبة تحميل oauth2client
```

أو من داخل مشروعك:

```apl
استورد oauth2client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oauth2client`، فلازم تكون متسطبة:

```
pip install oauth2client
```

## الكلمات اللي بتضيفها

**157 عنصراً عربياً** (الدوال: 129، الثوابت: 28).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `أوث2_كلاينت_ترانسبورت_جلب_مخزّن_هتب` | `oauth2client.transport.get_cached_http` | دالة |
| `أوث2_كلاينت_ترانسبورت_جلب_هتب_وبجيكت` | `oauth2client.transport.get_http_object` | دالة |
| `أوث2_كلاينت_ترانسبورت_ريكويست` | `oauth2client.transport.request` | دالة |
| `أوث2_كلاينت_ترانسبورت_كلين_هيديرس` | `oauth2client.transport.clean_headers` | دالة |
| `أوث2_كلاينت_ترانسبورت_ميموري_ذاكرة_مؤقتة` | `oauth2client.transport.MemoryCache` | دالة |
| `أوث2_كلاينت_ترانسبورت_ميموري_ذاكرة_مؤقتة_احذف` | `oauth2client.transport.MemoryCache.delete` | دالة |
| `أوث2_كلاينت_ترانسبورت_ميموري_ذاكرة_مؤقتة_جلب` | `oauth2client.transport.MemoryCache.get` | دالة |
| `أوث2_كلاينت_ترانسبورت_ميموري_ذاكرة_مؤقتة_ضبط` | `oauth2client.transport.MemoryCache.set` | دالة |
| `أوث2_كلاينت_ترانسبورت_وراب_هتب_فور_اوث` | `oauth2client.transport.wrap_http_for_auth` | دالة |
| `أوث2_كلاينت_ترانسبورت_وراب_هتب_فور_جوت_اكسيس` | `oauth2client.transport.wrap_http_for_jwt_access` | دالة |
| `أوث2_كلاينت_تولس_شغّل_فلو` | `oauth2client.tools.run_flow` | دالة |
| `أوث2_كلاينت_تولس_كلينت_ريديريكت_سيرفير` | `oauth2client.tools.ClientRedirectServer` | دالة |
| `أوث2_كلاينت_تولس_كلينت_ريديريكت_هاندلير` | `oauth2client.tools.ClientRedirectHandler` | دالة |
| `أوث2_كلاينت_تولس_كلينت_ريديريكت_هاندلير_دو_GET` | `oauth2client.tools.ClientRedirectHandler.do_GET` | دالة |
| `أوث2_كلاينت_تولس_كلينت_ريديريكت_هاندلير_سجل_ميساج` | `oauth2client.tools.ClientRedirectHandler.log_message` | دالة |
| `أوث2_كلاينت_تولس_ميساج_يف_ميسينج` | `oauth2client.tools.message_if_missing` | دالة |
| `أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس` | `oauth2client.service_account.ServiceAccountCredentials` | دالة |
| `أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_إنشاء_ديليجاتيد` | `oauth2client.service_account.ServiceAccountCredentials.create_delegated` | دالة |
| `أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_إنشاء_سكوبيد` | `oauth2client.service_account.ServiceAccountCredentials.create_scoped` | دالة |
| `أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_إنشاء_سكوبيد_ريكويريد` | `oauth2client.service_account.ServiceAccountCredentials.create_scoped_required` | دالة |
| `أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_إنشاء_ويث_كليمس` | `oauth2client.service_account.ServiceAccountCredentials.create_with_claims` | دالة |
| `أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_سيجن_بلوب` | `oauth2client.service_account.ServiceAccountCredentials.sign_blob` | دالة |
| `أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_فروم_ب_12_كيفيل` | `oauth2client.service_account.ServiceAccountCredentials.from_p12_keyfile` | دالة |
| `أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_فروم_ب_12_كيفيل_بوفير` | `oauth2client.service_account.ServiceAccountCredentials.from_p12_keyfile_buffer` | دالة |
| `أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_فروم_جسون` | `oauth2client.service_account.ServiceAccountCredentials.from_json` | دالة |
| `أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_فروم_جسون_كيفيل_اسم` | `oauth2client.service_account.ServiceAccountCredentials.from_json_keyfile_name` | دالة |
| `أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_فروم_جسون_كيفيل_قاموس` | `oauth2client.service_account.ServiceAccountCredentials.from_json_keyfile_dict` | دالة |
| `أوث2_كلاينت_كريبت_اب_يدينتيتي_خطأ` | `oauth2client.crypt.AppIdentityError` | دالة |
| `أوث2_كلاينت_كريبت_فيريفي_سيجنيد_جوت_ويث_سيرتس` | `oauth2client.crypt.verify_signed_jwt_with_certs` | دالة |
| `أوث2_كلاينت_كريبت_ماك_سيجنيد_جوت` | `oauth2client.crypt.make_signed_jwt` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_ديفيك_كود_خطأ` | `oauth2client.client.OAuth2DeviceCodeError` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس` | `oauth2client.client.OAuth2Credentials` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_ابلي` | `oauth2client.client.OAuth2Credentials.apply` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_اوثوريز` | `oauth2client.client.OAuth2Credentials.authorize` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_جلب_اكسيس_توكين` | `oauth2client.client.OAuth2Credentials.get_access_token` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_ريتريف_سكوبيس` | `oauth2client.client.OAuth2Credentials.retrieve_scopes` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_ريفريش` | `oauth2client.client.OAuth2Credentials.refresh` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_ريفوك` | `oauth2client.client.OAuth2Credentials.revoke` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_ضبط_ستور` | `oauth2client.client.OAuth2Credentials.set_store` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_فروم_جسون` | `oauth2client.client.OAuth2Credentials.from_json` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_كريدينتيالس_يملك_سكوبيس` | `oauth2client.client.OAuth2Credentials.has_scopes` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_ويب_سيرفير_فلو` | `oauth2client.client.OAuth2WebServerFlow` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_ويب_سيرفير_فلو_ستيب_1_جلب_اوثوريز_ورل` | `oauth2client.client.OAuth2WebServerFlow.step1_get_authorize_url` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_ويب_سيرفير_فلو_ستيب_1_جلب_ديفيك_اند_وسير_كوديس` | `oauth2client.client.OAuth2WebServerFlow.step1_get_device_and_user_codes` | دالة |
| `أوث2_كلاينت_كلينت_O_اوث_2_ويب_سيرفير_فلو_ستيب_2_يكستشانج` | `oauth2client.client.OAuth2WebServerFlow.step2_exchange` | دالة |
| `أوث2_كلاينت_كلينت_ابليكاتيون_افتراضي_كريدينتيالس_خطأ` | `oauth2client.client.ApplicationDefaultCredentialsError` | دالة |
| `أوث2_كلاينت_كلينت_اسيرتيون_كريدينتيالس` | `oauth2client.client.AssertionCredentials` | دالة |
| `أوث2_كلاينت_كلينت_اسيرتيون_كريدينتيالس_سيجن_بلوب` | `oauth2client.client.AssertionCredentials.sign_blob` | دالة |
| `أوث2_كلاينت_كلينت_اكسيس_توكين_ريفريش_خطأ` | `oauth2client.client.AccessTokenRefreshError` | دالة |
| `أوث2_كلاينت_كلينت_اكسيس_توكين_كريدينتيالس` | `oauth2client.client.AccessTokenCredentials` | دالة |
| `أوث2_كلاينت_كلينت_اكسيس_توكين_كريدينتيالس_خطأ` | `oauth2client.client.AccessTokenCredentialsError` | دالة |
| `أوث2_كلاينت_كلينت_اكسيس_توكين_كريدينتيالس_فروم_جسون` | `oauth2client.client.AccessTokenCredentials.from_json` | دالة |
| `أوث2_كلاينت_كلينت_اكسيس_توكين_معلومات` | `oauth2client.client.AccessTokenInfo` | دالة |
| `أوث2_كلاينت_كلينت_توكين_ريفوك_خطأ` | `oauth2client.client.TokenRevokeError` | دالة |
| `أوث2_كلاينت_كلينت_جوجل_كريدينتيالس` | `oauth2client.client.GoogleCredentials` | دالة |
| `أوث2_كلاينت_كلينت_جوجل_كريدينتيالس_إنشاء_سكوبيد` | `oauth2client.client.GoogleCredentials.create_scoped` | دالة |
| `أوث2_كلاينت_كلينت_جوجل_كريدينتيالس_إنشاء_سكوبيد_ريكويريد` | `oauth2client.client.GoogleCredentials.create_scoped_required` | دالة |
| `أوث2_كلاينت_كلينت_جوجل_كريدينتيالس_جلب_ابليكاتيون_افتراضي` | `oauth2client.client.GoogleCredentials.get_application_default` | دالة |
| `أوث2_كلاينت_كلينت_جوجل_كريدينتيالس_فروم_تدفق` | `oauth2client.client.GoogleCredentials.from_stream` | دالة |
| `أوث2_كلاينت_كلينت_جوجل_كريدينتيالس_فروم_جسون` | `oauth2client.client.GoogleCredentials.from_json` | دالة |
| `أوث2_كلاينت_كلينت_خطأ` | `oauth2client.client.Error` | دالة |
| `أوث2_كلاينت_كلينت_ديفيك_فلو_معلومات` | `oauth2client.client.DeviceFlowInfo` | دالة |
| `أوث2_كلاينت_كلينت_ديفيك_فلو_معلومات_فروم_ريسبونس` | `oauth2client.client.DeviceFlowInfo.FromResponse` | دالة |
| `أوث2_كلاينت_كلينت_ساف_إلى_ويل_كنون_ملف` | `oauth2client.client.save_to_well_known_file` | دالة |
| `أوث2_كلاينت_كلينت_ستوراج` | `oauth2client.client.Storage` | دالة |
| `أوث2_كلاينت_كلينت_ستوراج_احذف` | `oauth2client.client.Storage.delete` | دالة |
| `أوث2_كلاينت_كلينت_ستوراج_اكوير_قفل` | `oauth2client.client.Storage.acquire_lock` | دالة |
| `أوث2_كلاينت_كلينت_ستوراج_بوت` | `oauth2client.client.Storage.put` | دالة |
| `أوث2_كلاينت_كلينت_ستوراج_جلب` | `oauth2client.client.Storage.get` | دالة |
| `أوث2_كلاينت_كلينت_ستوراج_ريليس_قفل` | `oauth2client.client.Storage.release_lock` | دالة |
| `أوث2_كلاينت_كلينت_ستوراج_لوكيد_احذف` | `oauth2client.client.Storage.locked_delete` | دالة |
| `أوث2_كلاينت_كلينت_ستوراج_لوكيد_بوت` | `oauth2client.client.Storage.locked_put` | دالة |
| `أوث2_كلاينت_كلينت_ستوراج_لوكيد_جلب` | `oauth2client.client.Storage.locked_get` | دالة |
| `أوث2_كلاينت_كلينت_سيتينجس` | `oauth2client.client.SETTINGS` | دالة |
| `أوث2_كلاينت_كلينت_فلو` | `oauth2client.client.Flow` | دالة |
| `أوث2_كلاينت_كلينت_فلو_فروم_كلينتسيكريتس` | `oauth2client.client.flow_from_clientsecrets` | دالة |
| `أوث2_كلاينت_كلينت_فلو_يكستشانج_خطأ` | `oauth2client.client.FlowExchangeError` | دالة |
| `أوث2_كلاينت_كلينت_فيريفي_جوت_توكين_خطأ` | `oauth2client.client.VerifyJwtTokenError` | دالة |
| `أوث2_كلاينت_كلينت_فيريفي_يد_توكين` | `oauth2client.client.verify_id_token` | دالة |
| `أوث2_كلاينت_كلينت_كريبتو_ونافيلابل_خطأ` | `oauth2client.client.CryptoUnavailableError` | دالة |
| `أوث2_كلاينت_كلينت_كريدينتيالس` | `oauth2client.client.Credentials` | دالة |
| `أوث2_كلاينت_كلينت_كريدينتيالس_إلى_جسون` | `oauth2client.client.Credentials.to_json` | دالة |
| `أوث2_كلاينت_كلينت_كريدينتيالس_ابلي` | `oauth2client.client.Credentials.apply` | دالة |
| `أوث2_كلاينت_كلينت_كريدينتيالس_اوثوريز` | `oauth2client.client.Credentials.authorize` | دالة |
| `أوث2_كلاينت_كلينت_كريدينتيالس_جديد_فروم_جسون` | `oauth2client.client.Credentials.new_from_json` | دالة |
| `أوث2_كلاينت_كلينت_كريدينتيالس_ريفريش` | `oauth2client.client.Credentials.refresh` | دالة |
| `أوث2_كلاينت_كلينت_كريدينتيالس_ريفوك` | `oauth2client.client.Credentials.revoke` | دالة |
| `أوث2_كلاينت_كلينت_كريدينتيالس_فروم_جسون` | `oauth2client.client.Credentials.from_json` | دالة |
| `أوث2_كلاينت_كلينت_كريدينتيالس_فروم_كلينتسيكريتس_اند_كود` | `oauth2client.client.credentials_from_clientsecrets_and_code` | دالة |
| `أوث2_كلاينت_كلينت_كريدينتيالس_فروم_كود` | `oauth2client.client.credentials_from_code` | دالة |
| `أوث2_كلاينت_كلينت_نون_اسي_هيدير_خطأ` | `oauth2client.client.NonAsciiHeaderError` | دالة |
| `أوث2_كلاينت_كلينت_هتب_اكسيس_توكين_ريفريش_خطأ` | `oauth2client.client.HttpAccessTokenRefreshError` | دالة |
| `أوث2_كلاينت_كلينت_ونكنون_كلينت_سيكريتس_فلو_خطأ` | `oauth2client.client.UnknownClientSecretsFlowError` | دالة |
| `أوث2_كلاينت_كلينتسيكريتس_حمّل` | `oauth2client.clientsecrets.load` | دالة |
| `أوث2_كلاينت_كلينتسيكريتس_خطأ` | `oauth2client.clientsecrets.Error` | دالة |
| `أوث2_كلاينت_كلينتسيكريتس_لودس` | `oauth2client.clientsecrets.loads` | دالة |
| `أوث2_كلاينت_كلينتسيكريتس_لودفيل` | `oauth2client.clientsecrets.loadfile` | دالة |
| `أوث2_كلاينت_كلينتسيكريتس_ينفاليد_كلينت_سيكريتس_خطأ` | `oauth2client.clientsecrets.InvalidClientSecretsError` | دالة |
| `أوث2_كلاينت_كونتريب_جك_اب_اسيرتيون_كريدينتيالس` | `oauth2client.contrib.gce.AppAssertionCredentials` | دالة |
| `أوث2_كلاينت_كونتريب_جك_اب_اسيرتيون_كريدينتيالس_إلى_جسون` | `oauth2client.contrib.gce.AppAssertionCredentials.to_json` | دالة |
| `أوث2_كلاينت_كونتريب_جك_اب_اسيرتيون_كريدينتيالس_إنشاء_سكوبيد_ريكويريد` | `oauth2client.contrib.gce.AppAssertionCredentials.create_scoped_required` | دالة |
| `أوث2_كلاينت_كونتريب_جك_اب_اسيرتيون_كريدينتيالس_ريتريف_سكوبيس` | `oauth2client.contrib.gce.AppAssertionCredentials.retrieve_scopes` | دالة |
| `أوث2_كلاينت_كونتريب_جك_اب_اسيرتيون_كريدينتيالس_سيجن_بلوب` | `oauth2client.contrib.gce.AppAssertionCredentials.sign_blob` | دالة |
| `أوث2_كلاينت_كونتريب_جك_اب_اسيرتيون_كريدينتيالس_فروم_جسون` | `oauth2client.contrib.gce.AppAssertionCredentials.from_json` | دالة |
| `أوث2_كلاينت_كونتريب_ديفشيل_خطأ` | `oauth2client.contrib.devshell.Error` | دالة |
| `أوث2_كلاينت_كونتريب_ديفشيل_ديفشيل_كريدينتيالس` | `oauth2client.contrib.devshell.DevshellCredentials` | دالة |
| `أوث2_كلاينت_كونتريب_ديفشيل_ديفشيل_كريدينتيالس_فروم_جسون` | `oauth2client.contrib.devshell.DevshellCredentials.from_json` | دالة |
| `أوث2_كلاينت_كونتريب_ديفشيل_كريدينتيال_معلومات_ريسبونس` | `oauth2client.contrib.devshell.CredentialInfoResponse` | دالة |
| `أوث2_كلاينت_كونتريب_ديفشيل_كومونيكاتيون_خطأ` | `oauth2client.contrib.devshell.CommunicationError` | دالة |
| `أوث2_كلاينت_كونتريب_ديفشيل_نو_ديفشيل_سيرفير` | `oauth2client.contrib.devshell.NoDevshellServer` | دالة |
| `أوث2_كلاينت_كونتريب_ديكتيوناري_ستوراج_ديكتيوناري_ستوراج` | `oauth2client.contrib.dictionary_storage.DictionaryStorage` | دالة |
| `أوث2_كلاينت_كونتريب_ديكتيوناري_ستوراج_ديكتيوناري_ستوراج_لوكيد_احذف` | `oauth2client.contrib.dictionary_storage.DictionaryStorage.locked_delete` | دالة |
| `أوث2_كلاينت_كونتريب_ديكتيوناري_ستوراج_ديكتيوناري_ستوراج_لوكيد_بوت` | `oauth2client.contrib.dictionary_storage.DictionaryStorage.locked_put` | دالة |
| `أوث2_كلاينت_كونتريب_ديكتيوناري_ستوراج_ديكتيوناري_ستوراج_لوكيد_جلب` | `oauth2client.contrib.dictionary_storage.DictionaryStorage.locked_get` | دالة |
| `أوث2_كلاينت_كونتريب_سقلالتشيمي_ستوراج` | `oauth2client.contrib.sqlalchemy.Storage` | دالة |
| `أوث2_كلاينت_كونتريب_سقلالتشيمي_ستوراج_لوكيد_احذف` | `oauth2client.contrib.sqlalchemy.Storage.locked_delete` | دالة |
| `أوث2_كلاينت_كونتريب_سقلالتشيمي_ستوراج_لوكيد_بوت` | `oauth2client.contrib.sqlalchemy.Storage.locked_put` | دالة |
| `أوث2_كلاينت_كونتريب_سقلالتشيمي_ستوراج_لوكيد_جلب` | `oauth2client.contrib.sqlalchemy.Storage.locked_get` | دالة |
| `أوث2_كلاينت_كونتريب_سقلالتشيمي_كريدينتيالس_نوع` | `oauth2client.contrib.sqlalchemy.CredentialsType` | دالة |
| `أوث2_كلاينت_كونتريب_كسرفوتيل_جينيرات_توكين` | `oauth2client.contrib.xsrfutil.generate_token` | دالة |
| `أوث2_كلاينت_كونتريب_كسرفوتيل_فاليدات_توكين` | `oauth2client.contrib.xsrfutil.validate_token` | دالة |
| `أوث2_كلاينت_كونتريب_كيرينج_ستوراج_ستوراج` | `oauth2client.contrib.keyring_storage.Storage` | دالة |
| `أوث2_كلاينت_كونتريب_كيرينج_ستوراج_ستوراج_لوكيد_احذف` | `oauth2client.contrib.keyring_storage.Storage.locked_delete` | دالة |
| `أوث2_كلاينت_كونتريب_كيرينج_ستوراج_ستوراج_لوكيد_بوت` | `oauth2client.contrib.keyring_storage.Storage.locked_put` | دالة |
| `أوث2_كلاينت_كونتريب_كيرينج_ستوراج_ستوراج_لوكيد_جلب` | `oauth2client.contrib.keyring_storage.Storage.locked_get` | دالة |
| `أوث2_كلاينت_ملف_ستوراج` | `oauth2client.file.Storage` | دالة |
| `أوث2_كلاينت_ملف_ستوراج_لوكيد_احذف` | `oauth2client.file.Storage.locked_delete` | دالة |
| `أوث2_كلاينت_ملف_ستوراج_لوكيد_بوت` | `oauth2client.file.Storage.locked_put` | دالة |
| `أوث2_كلاينت_ملف_ستوراج_لوكيد_جلب` | `oauth2client.file.Storage.locked_get` | دالة |
| `أوث2_كلاينت_جوجل_AUTH_URI` | `oauth2client.GOOGLE_AUTH_URI` | ثابت |
| `أوث2_كلاينت_جوجل_TOKEN_INFO_URI` | `oauth2client.GOOGLE_TOKEN_INFO_URI` | ثابت |
| `أوث2_كلاينت_جوجل_TOKEN_URI` | `oauth2client.GOOGLE_TOKEN_URI` | ثابت |
| `أوث2_كلاينت_جوجل_ديفيك_URI` | `oauth2client.GOOGLE_DEVICE_URI` | ثابت |
| `أوث2_كلاينت_جوجل_ريفوك_URI` | `oauth2client.GOOGLE_REVOKE_URI` | ثابت |
| `أوث2_كلاينت_سيرفيك_اكاونت_سيرفيك_اكاونت_كريدينتيالس_MAX_TOKEN_ليفيتيم_SECS` | `oauth2client.service_account.ServiceAccountCredentials.MAX_TOKEN_LIFETIME_SECS` | ثابت |
| `أوث2_كلاينت_كريبت_AUTH_TOKEN_ليفيتيم_SECS` | `oauth2client.crypt.AUTH_TOKEN_LIFETIME_SECS` | ثابت |
| `أوث2_كلاينت_كريبت_CLOCK_SKEW_SECS` | `oauth2client.crypt.CLOCK_SKEW_SECS` | ثابت |
| `أوث2_كلاينت_كريبت_MAX_TOKEN_ليفيتيم_SECS` | `oauth2client.crypt.MAX_TOKEN_LIFETIME_SECS` | ثابت |
| `أوث2_كلاينت_كلينت_ADC_HELP_MSG` | `oauth2client.client.ADC_HELP_MSG` | ثابت |
| `أوث2_كلاينت_كلينت_GCE_ميتاداتا_مهلة` | `oauth2client.client.GCE_METADATA_TIMEOUT` | ثابت |
| `أوث2_كلاينت_كلينت_HAS_كريبتو` | `oauth2client.client.HAS_CRYPTO` | ثابت |
| `أوث2_كلاينت_كلينت_HAS_وبينسل` | `oauth2client.client.HAS_OPENSSL` | ثابت |
| `أوث2_كلاينت_كلينت_ID_TOKEN_فيريفيكاتون_CERTS` | `oauth2client.client.ID_TOKEN_VERIFICATON_CERTS` | ثابت |
| `أوث2_كلاينت_كلينت_ID_TOKEN_فيريفيكاتيون_CERTS` | `oauth2client.client.ID_TOKEN_VERIFICATION_CERTS` | ثابت |
| `أوث2_كلاينت_كلينت_NO_GCE_CHECK` | `oauth2client.client.NO_GCE_CHECK` | ثابت |
| `أوث2_كلاينت_كلينت_OOB_رد_نداء_URN` | `oauth2client.client.OOB_CALLBACK_URN` | ثابت |
| `أوث2_كلاينت_كلينت_افتراضي_ENV_NAME` | `oauth2client.client.DEFAULT_ENV_NAME` | ثابت |
| `أوث2_كلاينت_كلينت_اوثوريزيد_USER` | `oauth2client.client.AUTHORIZED_USER` | ثابت |
| `أوث2_كلاينت_كلينت_جوجل_ابليكاتيون_كريدينتيالس` | `oauth2client.client.GOOGLE_APPLICATION_CREDENTIALS` | ثابت |
| `أوث2_كلاينت_كلينت_سيرفيك_اكاونت` | `oauth2client.client.SERVICE_ACCOUNT` | ثابت |
| `أوث2_كلاينت_كلينت_يكسبيري_فورمات` | `oauth2client.client.EXPIRY_FORMAT` | ثابت |
| `أوث2_كلاينت_كلينتسيكريتس_TYPE_WEB` | `oauth2client.clientsecrets.TYPE_WEB` | ثابت |
| `أوث2_كلاينت_كلينتسيكريتس_TYPE_ينستاليد` | `oauth2client.clientsecrets.TYPE_INSTALLED` | ثابت |
| `أوث2_كلاينت_كونتريب_ديفشيل_ديفشيل_ENV` | `oauth2client.contrib.devshell.DEVSHELL_ENV` | ثابت |
| `أوث2_كلاينت_كونتريب_ديفشيل_كريدينتيال_INFO_ريكويست_JSON` | `oauth2client.contrib.devshell.CREDENTIAL_INFO_REQUEST_JSON` | ثابت |
| `أوث2_كلاينت_كونتريب_كسرفوتيل_افتراضي_مهلة_SECS` | `oauth2client.contrib.xsrfutil.DEFAULT_TIMEOUT_SECS` | ثابت |
| `أوث2_كلاينت_كونتريب_كسرفوتيل_ديليميتير` | `oauth2client.contrib.xsrfutil.DELIMITER` | ثابت |
