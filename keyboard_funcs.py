"""مولّد تلقائياً — مكتبة keyboard لـ APL.

مكتبة keyboard للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية keyboard، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KEYBOARD_FUNCS = {
    "كيبورد_أضف_ابريفياتيون": "keyboard.add_abbreviation",
    "كيبورد_أضف_كلمة_ليستينير": "keyboard.add_word_listener",
    "كيبورد_أضف_هوتكي": "keyboard.add_hotkey",
    "كيبورد_إيقاف_ريكوردينج": "keyboard.stop_recording",
    "كيبورد_احذف_كلمة_ليستينير": "keyboard.remove_word_listener",
    "كيبورد_احذف_هوتكي": "keyboard.remove_hotkey",
    "كيبورد_استدعاء_لاتير": "keyboard.call_later",
    "كيبورد_اقرأ_مفتاح": "keyboard.read_key",
    "كيبورد_اقرأ_هوتكي": "keyboard.read_hotkey",
    "كيبورد_اقرأ_يفينت": "keyboard.read_event",
    "كيبورد_اكتب": "keyboard.write",
    "كيبورد_انتظار": "keyboard.wait",
    "كيبورد_بارس_هوتكي": "keyboard.parse_hotkey",
    "كيبورد_بارس_هوتكي_توافيق": "keyboard.parse_hotkey_combinations",
    "كيبورد_بدء_ريكوردينج": "keyboard.start_recording",
    "كيبورد_بريس": "keyboard.press",
    "كيبورد_بلوك_مفتاح": "keyboard.block_key",
    "كيبورد_بلي": "keyboard.play",
    "كيبورد_جلب_تيبيد_سترينجس": "keyboard.get_typed_strings",
    "كيبورد_جلب_هوتكي_اسم": "keyboard.get_hotkey_name",
    "كيبورد_ريستور_حالة": "keyboard.restore_state",
    "كيبورد_ريستور_موديفيرس": "keyboard.restore_modifiers",
    "كيبورد_ريكورد": "keyboard.record",
    "كيبورد_ريليس": "keyboard.release",
    "كيبورد_ريماب_مفتاح": "keyboard.remap_key",
    "كيبورد_ريماب_هوتكي": "keyboard.remap_hotkey",
    "كيبورد_ستاش_حالة": "keyboard.stash_state",
    "كيبورد_سيند": "keyboard.send",
    "كيبورد_عند_بريس": "keyboard.on_press",
    "كيبورد_عند_بريس_مفتاح": "keyboard.on_press_key",
    "كيبورد_عند_ريليس": "keyboard.on_release",
    "كيبورد_عند_ريليس_مفتاح": "keyboard.on_release_key",
    "كيبورد_ماوس_انتظار": "keyboard.mouse.wait",
    "كيبورد_ماوس_بريس": "keyboard.mouse.press",
    "كيبورد_ماوس_بلي": "keyboard.mouse.play",
    "كيبورد_ماوس_جلب_بوسيتيون": "keyboard.mouse.get_position",
    "كيبورد_ماوس_داوبل_كليك": "keyboard.mouse.double_click",
    "كيبورد_ماوس_دراج": "keyboard.mouse.drag",
    "كيبورد_ماوس_ريكورد": "keyboard.mouse.record",
    "كيبورد_ماوس_ريليس": "keyboard.mouse.release",
    "كيبورد_ماوس_عند_بوتون": "keyboard.mouse.on_button",
    "كيبورد_ماوس_عند_داوبل_كليك": "keyboard.mouse.on_double_click",
    "كيبورد_ماوس_عند_كليك": "keyboard.mouse.on_click",
    "كيبورد_ماوس_عند_ميدل_كليك": "keyboard.mouse.on_middle_click",
    "كيبورد_ماوس_عند_يمين_كليك": "keyboard.mouse.on_right_click",
    "كيبورد_ماوس_كليك": "keyboard.mouse.click",
    "كيبورد_ماوس_موف": "keyboard.mouse.move",
    "كيبورد_ماوس_هل_بريسيد": "keyboard.mouse.is_pressed",
    "كيبورد_ماوس_هوك": "keyboard.mouse.hook",
    "كيبورد_ماوس_ونهوك": "keyboard.mouse.unhook",
    "كيبورد_ماوس_ونهوك_كل": "keyboard.mouse.unhook_all",
    "كيبورد_ماوس_وهيل": "keyboard.mouse.wheel",
    "كيبورد_ماوس_يمين_كليك": "keyboard.mouse.right_click",
    "كيبورد_مفتاح_إلى_سكان_كوديس": "keyboard.key_to_scan_codes",
    "كيبورد_هل_بريسيد": "keyboard.is_pressed",
    "كيبورد_هل_موديفير": "keyboard.is_modifier",
    "كيبورد_هوك": "keyboard.hook",
    "كيبورد_هوك_مفتاح": "keyboard.hook_key",
    "كيبورد_ونهوك": "keyboard.unhook",
    "كيبورد_ونهوك_كل": "keyboard.unhook_all",
    "كيبورد_ونهوك_كل_هوتكيس": "keyboard.unhook_all_hotkeys",
}

KEYBOARD_CONSTS = {
    "كيبورد_KEY_DOWN": "keyboard.KEY_DOWN",
    "كيبورد_KEY_UP": "keyboard.KEY_UP",
    "كيبورد_ماوس_DOWN": "keyboard.mouse.DOWN",
    "كيبورد_ماوس_LEFT": "keyboard.mouse.LEFT",
    "كيبورد_ماوس_RIGHT": "keyboard.mouse.RIGHT",
    "كيبورد_ماوس_UP": "keyboard.mouse.UP",
    "كيبورد_ماوس_X": "keyboard.mouse.X",
    "كيبورد_ماوس_X2": "keyboard.mouse.X2",
    "كيبورد_ماوس_داوبل": "keyboard.mouse.DOUBLE",
    "كيبورد_ماوس_ميدل": "keyboard.mouse.MIDDLE",
}

IMPORT_MODULES = ['keyboard', 'keyboard.mouse']
IMPORT_CHECK = r"(?<![\w.])(?:keyboard)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KEYBOARD_HELP = [
    "# keyboard - مكتبة keyboard للغة APL",
]

_KEYBOARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _keyboard_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KEYBOARD_CONSTS:
        return KEYBOARD_CONSTS[word]
    if word in KEYBOARD_FUNCS:
        return KEYBOARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KEYBOARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KEYBOARD_TOKEN.sub(_keyboard_replace, text)
