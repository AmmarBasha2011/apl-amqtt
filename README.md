Last updated: 2026-12-11

# مكتبة amqtt للغة APL

مكتبة amqtt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `amqtt`.

## التثبيت

```
عمار مكتبة تحميل amqtt
```

أو من داخل مشروعك:

```apl
استورد amqtt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `amqtt`، فلازم تكون متسطبة:

```
pip install amqtt
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 42، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `امقت_بلوجينس_توبيك_ماتشير` | `amqtt.plugins.TopicMatcher` | دالة |
| `امقت_بلوجينس_توبيك_ماتشير_ار_توبيكس_الويد` | `amqtt.plugins.TopicMatcher.are_topics_allowed` | دالة |
| `امقت_بلوجينس_توبيك_ماتشير_هل_توبيك_الويد` | `amqtt.plugins.TopicMatcher.is_topic_allowed` | دالة |
| `امقت_سكريبتس_ديفيك_كريدس_ديفيك_كريدس` | `amqtt.scripts.device_creds.device_creds` | دالة |
| `امقت_سكريبتس_ديفيك_كريدس_مين` | `amqtt.scripts.device_creds.main` | دالة |
| `امقت_سكريبتس_سيرفير_كريدس_سيرفير_كريدس` | `amqtt.scripts.server_creds.server_creds` | دالة |
| `امقت_سكريبتس_سيرفير_كريدس_مين` | `amqtt.scripts.server_creds.main` | دالة |
| `امقت_سكريبتس_كا_كريدس_كا_كريدس` | `amqtt.scripts.ca_creds.ca_creds` | دالة |
| `امقت_سكريبتس_كا_كريدس_مين` | `amqtt.scripts.ca_creds.main` | دالة |
| `امقت_سكريبتس_ماناج_توبيكس_مين` | `amqtt.scripts.manage_topics.main` | دالة |
| `امقت_سكريبتس_ماناج_وسيرس_مين` | `amqtt.scripts.manage_users.main` | دالة |
| `امقت_كونتريب_بيانات_كلاس_قائمة_JSON` | `amqtt.contrib.DataClassListJSON` | دالة |
| `امقت_كونتريب_بيانات_كلاس_قائمة_JSON_بروسيس_بيند_بارام` | `amqtt.contrib.DataClassListJSON.process_bind_param` | دالة |
| `امقت_كونتريب_بيانات_كلاس_قائمة_JSON_بروسيس_ليتيرال_بارام` | `amqtt.contrib.DataClassListJSON.process_literal_param` | دالة |
| `امقت_كونتريب_بيانات_كلاس_قائمة_JSON_بروسيس_نتيجة_قيمة` | `amqtt.contrib.DataClassListJSON.process_result_value` | دالة |
| `امقت_كونتريب_دجانجو_ابس_امقت_دجانجو_إعداد` | `amqtt.contrib.django.apps.AmqttDjangoConfig` | دالة |
| `امقت_وتيلس_اقرأ_يامل_إعداد` | `amqtt.utils.read_yaml_config` | دالة |
| `امقت_وتيلس_جين_كلينت_يد` | `amqtt.utils.gen_client_id` | دالة |
| `امقت_وتيلس_فورمات_كلينت_ميساج` | `amqtt.utils.format_client_message` | دالة |
| `امقت_وتيلس_مخزّن_يمبورت` | `amqtt.utils.cached_import` | دالة |
| `امقت_وتيلس_يمبورت_نص` | `amqtt.utils.import_string` | دالة |
| `امقت_يرورس_AMQTT_خطأ` | `amqtt.errors.AMQTTError` | دالة |
| `امقت_يرورس_MQTT_خطأ` | `amqtt.errors.MQTTError` | دالة |
| `امقت_يرورس_بروتوكول_هاندلير_خطأ` | `amqtt.errors.ProtocolHandlerError` | دالة |
| `امقت_يرورس_بروكير_خطأ` | `amqtt.errors.BrokerError` | دالة |
| `امقت_يرورس_بلوجين_حمّل_خطأ` | `amqtt.errors.PluginLoadError` | دالة |
| `امقت_يرورس_بلوجين_خطأ` | `amqtt.errors.PluginError` | دالة |
| `امقت_يرورس_بلوجين_كورو_خطأ` | `amqtt.errors.PluginCoroError` | دالة |
| `امقت_يرورس_بلوجين_يمبورت_خطأ` | `amqtt.errors.PluginImportError` | دالة |
| `امقت_يرورس_بلوجين_ينيت_خطأ` | `amqtt.errors.PluginInitError` | دالة |
| `امقت_يرورس_بوب_اك_مهلة_خطأ` | `amqtt.errors.PubAckTimeoutError` | دالة |
| `امقت_يرورس_بوب_ريك_مهلة_خطأ` | `amqtt.errors.PubRecTimeoutError` | دالة |
| `امقت_يرورس_بوب_كومب_مهلة_خطأ` | `amqtt.errors.PubCompTimeoutError` | دالة |
| `امقت_يرورس_زيرو_طول_اقرأ_خطأ` | `amqtt.errors.ZeroLengthReadError` | دالة |
| `امقت_يرورس_كلينت_خطأ` | `amqtt.errors.ClientError` | دالة |
| `امقت_يرورس_كوديك_خطأ` | `amqtt.errors.CodecError` | دالة |
| `امقت_يرورس_كونيكت_خطأ` | `amqtt.errors.ConnectError` | دالة |
| `امقت_يرورس_نو_بيانات_خطأ` | `amqtt.errors.NoDataError` | دالة |
| `امقت_يفينتس_MQTT_يفينتس` | `amqtt.events.MQTTEvents` | دالة |
| `امقت_يفينتس_بروكير_يفينتس` | `amqtt.events.BrokerEvents` | دالة |
| `امقت_يفينتس_كلينت_يفينتس` | `amqtt.events.ClientEvents` | دالة |
| `امقت_يفينتس_يفينتس` | `amqtt.events.Events` | دالة |
| `امقت_يرورس_TYPE_تشيكينج` | `amqtt.errors.TYPE_CHECKING` | ثابت |
| `امقت_يفينتس_MQTT_يفينتس_باكيت_SENT` | `amqtt.events.MQTTEvents.PACKET_SENT` | ثابت |
| `امقت_يفينتس_MQTT_يفينتس_باكيت_ريسيفيد` | `amqtt.events.MQTTEvents.PACKET_RECEIVED` | ثابت |
| `امقت_يفينتس_بروكير_يفينتس_POST_START` | `amqtt.events.BrokerEvents.POST_START` | ثابت |
| `امقت_يفينتس_بروكير_يفينتس_POST_شوتدون` | `amqtt.events.BrokerEvents.POST_SHUTDOWN` | ثابت |
| `امقت_يفينتس_بروكير_يفينتس_PRE_START` | `amqtt.events.BrokerEvents.PRE_START` | ثابت |
| `امقت_يفينتس_بروكير_يفينتس_PRE_شوتدون` | `amqtt.events.BrokerEvents.PRE_SHUTDOWN` | ثابت |
| `امقت_يفينتس_بروكير_يفينتس_ريتينيد_ميساج` | `amqtt.events.BrokerEvents.RETAINED_MESSAGE` | ثابت |
| `امقت_يفينتس_بروكير_يفينتس_كلينت_ديسكونيكتيد` | `amqtt.events.BrokerEvents.CLIENT_DISCONNECTED` | ثابت |
| `امقت_يفينتس_بروكير_يفينتس_كلينت_سوبسكريبيد` | `amqtt.events.BrokerEvents.CLIENT_SUBSCRIBED` | ثابت |
| `امقت_يفينتس_بروكير_يفينتس_كلينت_كونيكتيد` | `amqtt.events.BrokerEvents.CLIENT_CONNECTED` | ثابت |
| `امقت_يفينتس_بروكير_يفينتس_كلينت_ونسوبسكريبيد` | `amqtt.events.BrokerEvents.CLIENT_UNSUBSCRIBED` | ثابت |
| `امقت_يفينتس_بروكير_يفينتس_ميساج_برودكاست` | `amqtt.events.BrokerEvents.MESSAGE_BROADCAST` | ثابت |
| `امقت_يفينتس_بروكير_يفينتس_ميساج_ريسيفيد` | `amqtt.events.BrokerEvents.MESSAGE_RECEIVED` | ثابت |
