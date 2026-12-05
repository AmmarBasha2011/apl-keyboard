# مكتبة keyboard للغة APL

مكتبة keyboard للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `keyboard`.

## التثبيت

```
عمار مكتبة تحميل keyboard
```

أو من داخل مشروعك:

```apl
استورد keyboard
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `keyboard`، فلازم تكون متسطبة:

```
pip install keyboard
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 61، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كيبورد_أضف_ابريفياتيون` | `keyboard.add_abbreviation` | دالة |
| `كيبورد_أضف_كلمة_ليستينير` | `keyboard.add_word_listener` | دالة |
| `كيبورد_أضف_هوتكي` | `keyboard.add_hotkey` | دالة |
| `كيبورد_إيقاف_ريكوردينج` | `keyboard.stop_recording` | دالة |
| `كيبورد_احذف_كلمة_ليستينير` | `keyboard.remove_word_listener` | دالة |
| `كيبورد_احذف_هوتكي` | `keyboard.remove_hotkey` | دالة |
| `كيبورد_استدعاء_لاتير` | `keyboard.call_later` | دالة |
| `كيبورد_اقرأ_مفتاح` | `keyboard.read_key` | دالة |
| `كيبورد_اقرأ_هوتكي` | `keyboard.read_hotkey` | دالة |
| `كيبورد_اقرأ_يفينت` | `keyboard.read_event` | دالة |
| `كيبورد_اكتب` | `keyboard.write` | دالة |
| `كيبورد_انتظار` | `keyboard.wait` | دالة |
| `كيبورد_بارس_هوتكي` | `keyboard.parse_hotkey` | دالة |
| `كيبورد_بارس_هوتكي_توافيق` | `keyboard.parse_hotkey_combinations` | دالة |
| `كيبورد_بدء_ريكوردينج` | `keyboard.start_recording` | دالة |
| `كيبورد_بريس` | `keyboard.press` | دالة |
| `كيبورد_بلوك_مفتاح` | `keyboard.block_key` | دالة |
| `كيبورد_بلي` | `keyboard.play` | دالة |
| `كيبورد_جلب_تيبيد_سترينجس` | `keyboard.get_typed_strings` | دالة |
| `كيبورد_جلب_هوتكي_اسم` | `keyboard.get_hotkey_name` | دالة |
| `كيبورد_ريستور_حالة` | `keyboard.restore_state` | دالة |
| `كيبورد_ريستور_موديفيرس` | `keyboard.restore_modifiers` | دالة |
| `كيبورد_ريكورد` | `keyboard.record` | دالة |
| `كيبورد_ريليس` | `keyboard.release` | دالة |
| `كيبورد_ريماب_مفتاح` | `keyboard.remap_key` | دالة |
| `كيبورد_ريماب_هوتكي` | `keyboard.remap_hotkey` | دالة |
| `كيبورد_ستاش_حالة` | `keyboard.stash_state` | دالة |
| `كيبورد_سيند` | `keyboard.send` | دالة |
| `كيبورد_عند_بريس` | `keyboard.on_press` | دالة |
| `كيبورد_عند_بريس_مفتاح` | `keyboard.on_press_key` | دالة |
| `كيبورد_عند_ريليس` | `keyboard.on_release` | دالة |
| `كيبورد_عند_ريليس_مفتاح` | `keyboard.on_release_key` | دالة |
| `كيبورد_ماوس_انتظار` | `keyboard.mouse.wait` | دالة |
| `كيبورد_ماوس_بريس` | `keyboard.mouse.press` | دالة |
| `كيبورد_ماوس_بلي` | `keyboard.mouse.play` | دالة |
| `كيبورد_ماوس_جلب_بوسيتيون` | `keyboard.mouse.get_position` | دالة |
| `كيبورد_ماوس_داوبل_كليك` | `keyboard.mouse.double_click` | دالة |
| `كيبورد_ماوس_دراج` | `keyboard.mouse.drag` | دالة |
| `كيبورد_ماوس_ريكورد` | `keyboard.mouse.record` | دالة |
| `كيبورد_ماوس_ريليس` | `keyboard.mouse.release` | دالة |
| `كيبورد_ماوس_عند_بوتون` | `keyboard.mouse.on_button` | دالة |
| `كيبورد_ماوس_عند_داوبل_كليك` | `keyboard.mouse.on_double_click` | دالة |
| `كيبورد_ماوس_عند_كليك` | `keyboard.mouse.on_click` | دالة |
| `كيبورد_ماوس_عند_ميدل_كليك` | `keyboard.mouse.on_middle_click` | دالة |
| `كيبورد_ماوس_عند_يمين_كليك` | `keyboard.mouse.on_right_click` | دالة |
| `كيبورد_ماوس_كليك` | `keyboard.mouse.click` | دالة |
| `كيبورد_ماوس_موف` | `keyboard.mouse.move` | دالة |
| `كيبورد_ماوس_هل_بريسيد` | `keyboard.mouse.is_pressed` | دالة |
| `كيبورد_ماوس_هوك` | `keyboard.mouse.hook` | دالة |
| `كيبورد_ماوس_ونهوك` | `keyboard.mouse.unhook` | دالة |
| `كيبورد_ماوس_ونهوك_كل` | `keyboard.mouse.unhook_all` | دالة |
| `كيبورد_ماوس_وهيل` | `keyboard.mouse.wheel` | دالة |
| `كيبورد_ماوس_يمين_كليك` | `keyboard.mouse.right_click` | دالة |
| `كيبورد_مفتاح_إلى_سكان_كوديس` | `keyboard.key_to_scan_codes` | دالة |
| `كيبورد_هل_بريسيد` | `keyboard.is_pressed` | دالة |
| `كيبورد_هل_موديفير` | `keyboard.is_modifier` | دالة |
| `كيبورد_هوك` | `keyboard.hook` | دالة |
| `كيبورد_هوك_مفتاح` | `keyboard.hook_key` | دالة |
| `كيبورد_ونهوك` | `keyboard.unhook` | دالة |
| `كيبورد_ونهوك_كل` | `keyboard.unhook_all` | دالة |
| `كيبورد_ونهوك_كل_هوتكيس` | `keyboard.unhook_all_hotkeys` | دالة |
| `كيبورد_KEY_DOWN` | `keyboard.KEY_DOWN` | ثابت |
| `كيبورد_KEY_UP` | `keyboard.KEY_UP` | ثابت |
| `كيبورد_ماوس_DOWN` | `keyboard.mouse.DOWN` | ثابت |
| `كيبورد_ماوس_LEFT` | `keyboard.mouse.LEFT` | ثابت |
| `كيبورد_ماوس_RIGHT` | `keyboard.mouse.RIGHT` | ثابت |
| `كيبورد_ماوس_UP` | `keyboard.mouse.UP` | ثابت |
| `كيبورد_ماوس_X` | `keyboard.mouse.X` | ثابت |
| `كيبورد_ماوس_X2` | `keyboard.mouse.X2` | ثابت |
| `كيبورد_ماوس_داوبل` | `keyboard.mouse.DOUBLE` | ثابت |
| `كيبورد_ماوس_ميدل` | `keyboard.mouse.MIDDLE` | ثابت |
