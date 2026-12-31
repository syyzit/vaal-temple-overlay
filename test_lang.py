import re, unittest

import lang
import lang_pl

CYRILLIC = re.compile('[а-яёА-ЯЁ]')
SITE = [    # what the solver says, one line for every rule in SITE_RULES
    'Turn 5', 'Upgrade Smithy I → II B2 with Juatalotli', 'Protect · Xopec C3', 'Reroll 3 cards · Puhuarte',
    'Leave the central vault closed B4', 'Don’t enter the Alchemy Lab III, the doors lock: C5', 'Don’t use the Smithy B2 · C3', 'Build toward D4',
    'Move the Architect', 'Skip this hand · hold Ctrl', 'No changes needed.', 'Spymaster at risk · B5',
    'Complete the ritual at B2. Enter at C2 and defeat Atziri. Use her medallion.', 'E1 connected. Royal Access at E2 is next.',
    'Connect the Architect at E4 in a level 75+ temple.', 'Defeat the Architect at E4. Open the console and choose Royal Access.',
    'Don’t open the temple yet. Connect E1.', 'Build your Snake · 3 of 12', 'Snake complete', 'Atziri · Door locked', 'The Architect’s door is locked · E4',
    'Connect a room to open the Architect’s door. He stays.', 'Connect more rooms before you open the temple. Or lose it.',
    'E1 connected. Place a room before you connect Royal Access at E2. Or not.',
    'Don’t connect Royal Access at E2 until you can reach E1 and have more rooms. Reach Atziri this turn.', 'Loot this run: Infusers + boss, Vault',
    'Behind the Architect: Infuser · B2', 'Architect · Detour needed', 'Atziri · Route open', 'Architect · 2 gaps', 'Leave B2 open if it clears',
    'Save Uromoti for B2 to C3', 'Reach D4', 'Finish the chain to D4', '3 Paths block the Snake. Kill', 'Paths block the Snake at B2 · C3. Kill',
    '4 Paths crowd your temple. Kill', 'Run for space. Close it', 'Keep your farm. Skip', 'Boss route blocked. Check', 'Skip the Architect · E4', 'Fight the Architect · E4',
    'Don’t connect Royal Access at E2 until you can reach E1. Reach Atziri this turn.',
    'Connect the Architect at E4 in a level 75+ temple. Reach the Architect this turn.', 'E1 connected. Royal Access at E2 is next. Reach Atziri this turn.',
    'Connect Royal Access at E1. Reach Atziri this turn.', 'No single card closes this gap. Build around it. Reach Atziri this turn.',
    'Complete the ritual at B2. Defeat Atziri. Use her medallion.', 'Reach Atziri this turn.', 'Zantipi Random Waystone mod', 'Use Zantipi ×2 3 → 5',
    'Estazunti · Architect Use before opening the temple E4', 'Hayoxi · Vault Reroll before opening the temple B2', 'Remove Uromoti 6/6 · full',
]
OWN = [     # what the overlay itself says, one line for every rule in OWN_RULES
    'Архитектор на E4 мешает змейке: убей его, и он переедет. Шанс на место лучше: 40%.', 'Карта Sacrifice Room: отдай Vault на B2, Smithy на C3 станет III.',
    'Убей Архитектора и возьми в консоли карту Royal Access. Наведи на неё курсор и нажми F7: покажу, куда поставить.',
    'Убил Архитектора? Обязательно возьми карту Royal Access. Наведи на неё курсор и нажми F7: покажу, куда поставить.',
    'Возьми в консоли карту Royal Access, это ключ к Атзири. Наведи на неё курсор и нажми F7: покажу, куда поставить.',
    'После этого хода в сумке 3 из 6', 'После этого хода в сумке 6 из 6: новые не влезут', 'хватит 2', 'Лучше всего: Vault', 'Уже хватает: Vault',
    'Подсказка закрыла 3 плиток. Убери курсор с храма.', 'Подсказка закрыла 3 плиток. Убери курсор с храма и сними ещё раз.',
    'Подсказка закрывает клетки: 2. Наведи на карту выше или ниже, чтобы проверить и их.', 'Ошибка: x', 'Забег идёт. Вернёшься, открой храм и нажми F7.',
    'Свернул в трей. Вернуть: F6.', 'Новый ход: нажми F7.', 'Храм закрыт. Нажми F7, посчитаю следующий ход.', 'Открой консоль храма и нажми F7.',
    'и ещё 4: номера на храме', 'Клавиша F7 занята другой программой. Поменяй её в настройках.', 'Скачиваю обновление: 40%',
    'Есть новая версия: 2.0. Обновляюсь и перезапущусь сам.', 'Есть новая версия: 2.0. Нажми сюда, чтобы обновить.',
    'Есть новая версия: 2.0. Нажми Shift+F7, там кнопка «Обновить сейчас».', 'Есть новая версия: 2.0', 'Версия 1.0', 'Estazunti · Architect Use before opening the temple E4',
    'Прочитать храм  F7',
]


class Lang(unittest.TestCase):
    def tearDown(self):
        lang.language = 'en'

    def test_polish_has_every_text(self):
        self.assertEqual(set(lang.SITE), set(lang_pl.SITE))
        self.assertEqual(set(lang.OWN), set(lang_pl.OWN))
        self.assertEqual([p for p, _ in lang.SITE_RULES], [p for p, _ in lang_pl.SITE_RULES])
        self.assertEqual([p for p, _ in lang.OWN_RULES], [p for p, _ in lang_pl.OWN_RULES])
        self.assertEqual([a for a, _ in lang.SLOTS], [a for a, _ in lang_pl.SLOTS])

    def test_every_rule(self):
        for rules, lines in ((lang_pl.SITE_RULES, SITE), (lang_pl.OWN_RULES, OWN)):
            self.assertEqual(len(rules), len(lines))
            for (pattern, _), line in zip(rules, lines):
                self.assertRegex(line, pattern)
                lang.language = 'pl'
                polish = lang.tr(line)
                self.assertNotEqual(polish, line)
                self.assertNotRegex(polish, CYRILLIC)
                self.assertNotRegex(polish, r'\\\d|\b(the|room|Reach|temple)\b')

    def test_windows_language(self):
        self.assertEqual([lang.pick(c) for c in (0x415, 0x409, 0x809, 0x419, 0x422, 0x407)], ['pl', 'en', 'en', 'ru', 'ru', 'en'])

    def test_language_buttons(self):
        self.assertEqual({k for k, _ in lang.NAMES}, set(lang.TEXTS))


if __name__ == '__main__':
    unittest.main()
