"""Windows 批处理约定：GBK 编码 + 全 CRLF（无 UTF-8 BOM、无裸 LF）。"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BAT_FILES = ["拉取.bat", "提交.bat", "工具箱.bat"]


class TestBatScripts(unittest.TestCase):
    def test_bat_files_are_gbk_and_crlf(self) -> None:
        for name in BAT_FILES:
            path = ROOT / name
            self.assertTrue(path.is_file(), f"missing {name}")
            raw = path.read_bytes()
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"{name}: UTF-8 BOM")
            raw.decode("gbk")
            self.assertEqual(
                raw.count(b"\n"),
                raw.count(b"\r\n"),
                f"{name}: bare LF found; must be all CRLF",
            )


if __name__ == "__main__":
    unittest.main()
