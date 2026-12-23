"""不連線、不需要 token：確認指令模組載入得起來，指令會送出該送的東西。"""
import os
import tempfile
import unittest
from unittest import mock

import discord

import bot as bot_module
from core import settings


class CommandModulesTest(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        # 測試不受本機的 setting.json 影響
        patcher = mock.patch.object(settings, "SETTING_PATH", os.path.join(tempfile.gettempdir(), "no-such-setting.json"))
        patcher.start()
        self.addCleanup(patcher.stop)
        # bot.main() 會載入所有模組，沒有 token 就停在連線之前
        with mock.patch.dict(os.environ):
            os.environ.pop("DISCORD_TOKEN", None)
            with self.assertRaisesRegex(SystemExit, "DISCORD_TOKEN"):
                await bot_module.main()
        self.bot = bot_module.bot
        self.ctx = mock.Mock(send=mock.AsyncMock())

    async def asyncTearDown(self):
        for name in list(self.bot.extensions):
            await self.bot.unload_extension(name)

    async def run_command(self, name):
        command = self.bot.get_command(name)
        await command.callback(command.cog, self.ctx)

    async def test_ping_replies_with_latency(self):
        with mock.patch.object(type(self.bot), "latency", new_callable=mock.PropertyMock, return_value=0.0421):
            await self.run_command("ping")
        self.ctx.send.assert_awaited_once_with("42(ms)")

    async def sent_picture(self):
        await self.run_command("pic")
        sent = self.ctx.send.await_args.kwargs["file"]
        self.assertIsInstance(sent, discord.File)
        self.addCleanup(sent.close)
        self.assertGreater(len(sent.fp.read()), 0)
        return sent.filename

    async def test_pic_works_without_settings_from_any_folder(self):
        before = os.getcwd()
        self.addCleanup(os.chdir, before)
        os.chdir(tempfile.gettempdir())
        self.assertIn(await self.sent_picture(), {"bad1.png", "bad2.png"})

    async def test_pic_uses_settings(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "setting.json")
            with open(path, mode="w", encoding="utf8") as f:
                f.write('{"picbad": ["pic/bad2.png"]}')
            with mock.patch.object(settings, "SETTING_PATH", path):
                self.assertEqual(await self.sent_picture(), "bad2.png")


if __name__ == "__main__":
    unittest.main()
