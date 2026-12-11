"""مولّد تلقائياً — مكتبة amqtt لـ APL.

مكتبة amqtt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية amqtt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AMQTT_FUNCS = {
    "امقت_بلوجينس_توبيك_ماتشير": "amqtt.plugins.TopicMatcher",
    "امقت_بلوجينس_توبيك_ماتشير_ار_توبيكس_الويد": "amqtt.plugins.TopicMatcher.are_topics_allowed",
    "امقت_بلوجينس_توبيك_ماتشير_هل_توبيك_الويد": "amqtt.plugins.TopicMatcher.is_topic_allowed",
    "امقت_سكريبتس_ديفيك_كريدس_ديفيك_كريدس": "amqtt.scripts.device_creds.device_creds",
    "امقت_سكريبتس_ديفيك_كريدس_مين": "amqtt.scripts.device_creds.main",
    "امقت_سكريبتس_سيرفير_كريدس_سيرفير_كريدس": "amqtt.scripts.server_creds.server_creds",
    "امقت_سكريبتس_سيرفير_كريدس_مين": "amqtt.scripts.server_creds.main",
    "امقت_سكريبتس_كا_كريدس_كا_كريدس": "amqtt.scripts.ca_creds.ca_creds",
    "امقت_سكريبتس_كا_كريدس_مين": "amqtt.scripts.ca_creds.main",
    "امقت_سكريبتس_ماناج_توبيكس_مين": "amqtt.scripts.manage_topics.main",
    "امقت_سكريبتس_ماناج_وسيرس_مين": "amqtt.scripts.manage_users.main",
    "امقت_كونتريب_بيانات_كلاس_قائمة_JSON": "amqtt.contrib.DataClassListJSON",
    "امقت_كونتريب_بيانات_كلاس_قائمة_JSON_بروسيس_بيند_بارام": "amqtt.contrib.DataClassListJSON.process_bind_param",
    "امقت_كونتريب_بيانات_كلاس_قائمة_JSON_بروسيس_ليتيرال_بارام": "amqtt.contrib.DataClassListJSON.process_literal_param",
    "امقت_كونتريب_بيانات_كلاس_قائمة_JSON_بروسيس_نتيجة_قيمة": "amqtt.contrib.DataClassListJSON.process_result_value",
    "امقت_كونتريب_دجانجو_ابس_امقت_دجانجو_إعداد": "amqtt.contrib.django.apps.AmqttDjangoConfig",
    "امقت_وتيلس_اقرأ_يامل_إعداد": "amqtt.utils.read_yaml_config",
    "امقت_وتيلس_جين_كلينت_يد": "amqtt.utils.gen_client_id",
    "امقت_وتيلس_فورمات_كلينت_ميساج": "amqtt.utils.format_client_message",
    "امقت_وتيلس_مخزّن_يمبورت": "amqtt.utils.cached_import",
    "امقت_وتيلس_يمبورت_نص": "amqtt.utils.import_string",
    "امقت_يرورس_AMQTT_خطأ": "amqtt.errors.AMQTTError",
    "امقت_يرورس_MQTT_خطأ": "amqtt.errors.MQTTError",
    "امقت_يرورس_بروتوكول_هاندلير_خطأ": "amqtt.errors.ProtocolHandlerError",
    "امقت_يرورس_بروكير_خطأ": "amqtt.errors.BrokerError",
    "امقت_يرورس_بلوجين_حمّل_خطأ": "amqtt.errors.PluginLoadError",
    "امقت_يرورس_بلوجين_خطأ": "amqtt.errors.PluginError",
    "امقت_يرورس_بلوجين_كورو_خطأ": "amqtt.errors.PluginCoroError",
    "امقت_يرورس_بلوجين_يمبورت_خطأ": "amqtt.errors.PluginImportError",
    "امقت_يرورس_بلوجين_ينيت_خطأ": "amqtt.errors.PluginInitError",
    "امقت_يرورس_بوب_اك_مهلة_خطأ": "amqtt.errors.PubAckTimeoutError",
    "امقت_يرورس_بوب_ريك_مهلة_خطأ": "amqtt.errors.PubRecTimeoutError",
    "امقت_يرورس_بوب_كومب_مهلة_خطأ": "amqtt.errors.PubCompTimeoutError",
    "امقت_يرورس_زيرو_طول_اقرأ_خطأ": "amqtt.errors.ZeroLengthReadError",
    "امقت_يرورس_كلينت_خطأ": "amqtt.errors.ClientError",
    "امقت_يرورس_كوديك_خطأ": "amqtt.errors.CodecError",
    "امقت_يرورس_كونيكت_خطأ": "amqtt.errors.ConnectError",
    "امقت_يرورس_نو_بيانات_خطأ": "amqtt.errors.NoDataError",
    "امقت_يفينتس_MQTT_يفينتس": "amqtt.events.MQTTEvents",
    "امقت_يفينتس_بروكير_يفينتس": "amqtt.events.BrokerEvents",
    "امقت_يفينتس_كلينت_يفينتس": "amqtt.events.ClientEvents",
    "امقت_يفينتس_يفينتس": "amqtt.events.Events",
}

AMQTT_CONSTS = {
    "امقت_يرورس_TYPE_تشيكينج": "amqtt.errors.TYPE_CHECKING",
    "امقت_يفينتس_MQTT_يفينتس_باكيت_SENT": "amqtt.events.MQTTEvents.PACKET_SENT",
    "امقت_يفينتس_MQTT_يفينتس_باكيت_ريسيفيد": "amqtt.events.MQTTEvents.PACKET_RECEIVED",
    "امقت_يفينتس_بروكير_يفينتس_POST_START": "amqtt.events.BrokerEvents.POST_START",
    "امقت_يفينتس_بروكير_يفينتس_POST_شوتدون": "amqtt.events.BrokerEvents.POST_SHUTDOWN",
    "امقت_يفينتس_بروكير_يفينتس_PRE_START": "amqtt.events.BrokerEvents.PRE_START",
    "امقت_يفينتس_بروكير_يفينتس_PRE_شوتدون": "amqtt.events.BrokerEvents.PRE_SHUTDOWN",
    "امقت_يفينتس_بروكير_يفينتس_ريتينيد_ميساج": "amqtt.events.BrokerEvents.RETAINED_MESSAGE",
    "امقت_يفينتس_بروكير_يفينتس_كلينت_ديسكونيكتيد": "amqtt.events.BrokerEvents.CLIENT_DISCONNECTED",
    "امقت_يفينتس_بروكير_يفينتس_كلينت_سوبسكريبيد": "amqtt.events.BrokerEvents.CLIENT_SUBSCRIBED",
    "امقت_يفينتس_بروكير_يفينتس_كلينت_كونيكتيد": "amqtt.events.BrokerEvents.CLIENT_CONNECTED",
    "امقت_يفينتس_بروكير_يفينتس_كلينت_ونسوبسكريبيد": "amqtt.events.BrokerEvents.CLIENT_UNSUBSCRIBED",
    "امقت_يفينتس_بروكير_يفينتس_ميساج_برودكاست": "amqtt.events.BrokerEvents.MESSAGE_BROADCAST",
    "امقت_يفينتس_بروكير_يفينتس_ميساج_ريسيفيد": "amqtt.events.BrokerEvents.MESSAGE_RECEIVED",
}

IMPORT_MODULES = ['amqtt', 'amqtt.contrib', 'amqtt.contrib.django.apps', 'amqtt.errors', 'amqtt.events', 'amqtt.plugins', 'amqtt.scripts.ca_creds', 'amqtt.scripts.device_creds', 'amqtt.scripts.manage_topics', 'amqtt.scripts.manage_users', 'amqtt.scripts.server_creds', 'amqtt.utils']
IMPORT_CHECK = r"(?<![\w.])(?:amqtt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AMQTT_HELP = [
    "# amqtt - مكتبة amqtt للغة APL",
]

_AMQTT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _amqtt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AMQTT_CONSTS:
        return AMQTT_CONSTS[word]
    if word in AMQTT_FUNCS:
        return AMQTT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AMQTT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AMQTT_TOKEN.sub(_amqtt_replace, text)
