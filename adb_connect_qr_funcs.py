"""مولّد تلقائياً — مكتبة adb_connect_qr لـ APL.

مكتبة adb_connect_qr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adb_connect_qr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADB_CONNECT_QR_FUNCS = {
    "مكتبة_ادب_غلاف_زوج_ديفيك": "adb_connect_qr.adb_wrapper.pair_device",
    "مكتبة_ادب_غلاف_كونيكت_ديفيك": "adb_connect_qr.adb_wrapper.connect_device",
    "مكتبة_قر_جينيراتور_برينت_قر_كود": "adb_connect_qr.qr_generator.print_qr_code",
    "مكتبة_قر_جينيراتور_جينيرات_بيرينج_نص": "adb_connect_qr.qr_generator.generate_pairing_string",
    "مكتبة_قر_جينيراتور_جينيرات_عشوائي_نص": "adb_connect_qr.qr_generator.generate_random_string",
    "مكتبة_مدنس_ليستينير_ادب_بيرينج_ليستينير": "adb_connect_qr.mdns_listener.AdbPairingListener",
    "مكتبة_مدنس_ليستينير_ادب_بيرينج_ليستينير_أضف_سيرفيك": "adb_connect_qr.mdns_listener.AdbPairingListener.add_service",
    "مكتبة_مدنس_ليستينير_ادب_بيرينج_ليستينير_احذف_سيرفيك": "adb_connect_qr.mdns_listener.AdbPairingListener.remove_service",
    "مكتبة_مدنس_ليستينير_ادب_بيرينج_ليستينير_حدّث_سيرفيك": "adb_connect_qr.mdns_listener.AdbPairingListener.update_service",
    "مكتبة_مدنس_ليستينير_ادب_بيرينج_ليستينير_عند_سيرفيك_فاوند": "adb_connect_qr.mdns_listener.AdbPairingListener.on_service_found",
    "مكتبة_مدنس_ليستينير_ديسكوفير_سيرفيك": "adb_connect_qr.mdns_listener.discover_service",
    "مكتبة_مين_مين": "adb_connect_qr.main.main",
}

ADB_CONNECT_QR_CONSTS = {
}

IMPORT_MODULES = ['adb_connect_qr', 'adb_connect_qr.adb_wrapper', 'adb_connect_qr.main', 'adb_connect_qr.mdns_listener', 'adb_connect_qr.qr_generator']
IMPORT_CHECK = r"(?<![\w.])(?:adb_connect_qr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADB_CONNECT_QR_HELP = [
    "# adb_connect_qr - مكتبة adb_connect_qr للغة APL",
]

_ADB_CONNECT_QR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adb_connect_qr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADB_CONNECT_QR_CONSTS:
        return ADB_CONNECT_QR_CONSTS[word]
    if word in ADB_CONNECT_QR_FUNCS:
        return ADB_CONNECT_QR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADB_CONNECT_QR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADB_CONNECT_QR_TOKEN.sub(_adb_connect_qr_replace, text)
