"""Befehlsmenü des KFZ-Bots: gültig für Telegram, deckt alle Handler ab, wird für den erlaubten Chat registriert."""
import asyncio
import os
import re
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

# Umgebung gewinnt gegen config.ini: so ist der Import unabhängig von der lokalen Konfiguration.
os.environ.update({"BOT_TOKEN": "test-token", "ANTHROPIC_API_KEY": "test-key", "ALLOWED_CHAT_ID": "4242"})

try:
    import bot
    HAVE_BOT = True
except Exception:                                   # fehlende Abhängigkeiten (telegram, anthropic)
    HAVE_BOT = False

CHAT = 4242


def register(allowed_chat):
    calls = []

    async def set_my_commands(commands, scope=None):
        calls.append((commands, scope))
    app = SimpleNamespace(bot=SimpleNamespace(set_my_commands=set_my_commands))
    saved = bot.ALLOWED_CHAT
    try:
        bot.ALLOWED_CHAT = allowed_chat
        asyncio.run(bot.register_command_menu(app))
    finally:
        bot.ALLOWED_CHAT = saved
    return calls


@unittest.skipUnless(HAVE_BOT, "bot.py nicht importierbar")
class CommandMenuTests(unittest.TestCase):
    def test_menu_commands_are_valid_for_telegram(self):
        names = [c.command for c in bot.COMMAND_MENU]
        self.assertEqual(len(names), len(set(names)))
        for command in bot.COMMAND_MENU:
            self.assertRegex(command.command, r"^[a-z0-9_]{1,32}$")
            self.assertTrue(1 <= len(command.description) <= 256)

    def test_every_menu_command_has_a_handler(self):
        source = (ROOT / "bot.py").read_text(encoding="utf-8")
        registered = set(re.findall(r'CommandHandler\("(\w+)"', source))
        self.assertEqual({c.command for c in bot.COMMAND_MENU}, registered)

    def test_menu_is_registered_for_the_allowed_chat_only(self):
        [(commands, scope)] = register(CHAT)
        self.assertEqual(commands, bot.COMMAND_MENU)
        self.assertEqual(scope.chat_id, CHAT)

    def test_open_bot_registers_menu_without_chat_scope(self):
        [(commands, scope)] = register(0)
        self.assertEqual(commands, bot.COMMAND_MENU)
        self.assertIsNone(scope)


if __name__ == "__main__":
    unittest.main()
