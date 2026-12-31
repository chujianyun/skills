"""Unit tests for skill-optimizer preflight_scan.py."""

import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import preflight_scan as ps  # noqa: E402


class PreflightScanTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def make_skill(self, name: str, skill_md: str, extra_files=None) -> Path:
        skill_dir = self.root / name
        skill_dir.mkdir(parents=True, exist_ok=True)
        (skill_dir / "SKILL.md").write_text(skill_md, encoding="utf-8")
        for rel, content in (extra_files or {}).items():
            target = skill_dir / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
        return skill_dir

    def test_packaged_optimizer_requires_its_scanner(self):
        root = Path(__file__).resolve().parents[1]
        target = self.make_skill("skill-optimizer", (root / "SKILL.md").read_text())
        shutil.copytree(root / "references", target / "references")
        findings = ps.scan_skill(target)["findings"]
        self.assertTrue(any(f["severity"] == "P0" and "preflight_scan.py" in f["message"]
                            for f in findings))

    def test_clean_minimal_skill_passes_with_zero_findings(self):
        skill_dir = self.make_skill(
            "clean-skill",
            (
                "---\n"
                "name: clean-skill\n"
                "description: 处理本地 CSV 汇总。用于统计列均值；不用于数据库运维。\n"
                "---\n\n"
                "# Clean Skill\n\n"
                "读取 [规则](references/rules.md) 并输出摘要。\n"
            ),
            extra_files={"references/rules.md": "# Rules\n\n简短规则。\n"},
        )
        res = ps.scan_skill(skill_dir)
        self.assertEqual(res["summary"], {"P0": 0, "P1": 0, "P2": 0})

    def test_over_200_line_reference_missing_toc_flagged_p1(self):
        long_doc = "# Long Guide\n\n## 第一节\n\n" + ("示例文本\n" * 205) + "\n## 第二节\n\n结束。\n"
        skill_dir = self.make_skill(
            "toc-missing",
            (
                "---\nname: toc-missing\ndescription: 示例技能。\n---\n\n"
                "# TOC Missing\n\n见 [指南](references/guide.md)。\n"
            ),
            extra_files={"references/guide.md": long_doc},
        )
        res = ps.scan_skill(skill_dir)
        codes = {(f["severity"], f["code"], f["file"]) for f in res["findings"]}
        self.assertIn(("P1", "missing_toc", "references/guide.md"), codes)

    def test_over_200_line_doc_with_valid_toc_passes(self):
        long_doc = (
            "# Long Guide\n\n"
            "## 目录\n\n"
            "- [一、总览](#一总览)\n"
            "- [二、细则](#二细则)\n"
            "- [三、验证](#三验证)\n\n"
            "## 一、总览\n\n"
            + ("说明行\n" * 100)
            + "\n## 二、细则\n\n"
            + ("细节行\n" * 110)
            + "\n## 三、验证\n\n完成。\n"
        )
        skill_dir = self.make_skill(
            "toc-valid",
            (
                "---\nname: toc-valid\ndescription: 示例技能。\n---\n\n"
                "# TOC Valid\n\n见 [指南](references/guide.md)。\n"
            ),
            extra_files={"references/guide.md": long_doc},
        )
        res = ps.scan_skill(skill_dir)
        self.assertEqual(res["summary"], {"P0": 0, "P1": 0, "P2": 0})

    def test_broken_toc_anchor_and_long_skill_md_detected(self):
        long_skill = (
            "---\nname: long-skill\ndescription: 长主文档测试。\n---\n\n"
            "# Long Skill\n\n"
            "## 目录\n\n"
            "- [存在章节](#存在章节)\n"
            "- [错误锚点](#根本不存在的标题)\n\n"
            "## 存在章节\n\n"
            + ("内容行\n" * 510)
        )
        skill_dir = self.make_skill("long-skill", long_skill)
        res = ps.scan_skill(skill_dir)
        codes = {(f["severity"], f["code"]) for f in res["findings"]}
        self.assertIn(("P1", "skill_too_long"), codes)
        self.assertIn(("P1", "broken_toc_anchor"), codes)

    def test_broken_reference_link_and_nested_depth_detected(self):
        skill_dir = self.make_skill(
            "ref-depth",
            (
                "---\nname: ref-depth\ndescription: 引用检查测试。\n---\n\n"
                "# Ref Depth\n\n"
                "读取 [一级文档](references/a.md) 和 [缺失文档](references/missing.md)。\n"
            ),
            extra_files={
                "references/a.md": "# A\n\n跳转 [隐藏二级文档](b.md)。\n",
                "references/b.md": "# B\n\n二级内容。\n",
            },
        )
        res = ps.scan_skill(skill_dir)
        codes = {(f["severity"], f["code"], f["file"]) for f in res["findings"]}
        self.assertIn(("P0", "broken_reference_link", "SKILL.md"), codes)
        self.assertIn(("P1", "nested_reference_depth", "references/a.md"), codes)

    def test_cross_reference_between_direct_refs_is_allowed(self):
        skill_dir = self.make_skill(
            "ref-direct",
            (
                "---\nname: ref-direct\ndescription: 交叉引用测试。\n---\n\n"
                "# Ref Direct\n\n"
                "读取 [A](references/a.md) 和 [B](references/b.md)。\n"
            ),
            extra_files={
                "references/a.md": "# A\n\n参见 [B](b.md#细节)。\n",
                "references/b.md": "# B\n\n## 细节\n\n正文。\n",
            },
        )
        res = ps.scan_skill(skill_dir)
        self.assertEqual(res["summary"], {"P0": 0, "P1": 0, "P2": 0})

    def test_multi_step_without_checklist_advises_p2_and_with_checklist_passes(self):
        no_checklist = (
            "---\nname: multi-no\ndescription: 多步骤无清单测试。\n---\n\n"
            "# Multi No\n\n"
            "### 1. 准备数据\n读取输入。\n\n"
            "### 2. 处理转换\n执行清洗。\n\n"
            "### 3. 校验输出\n核对格式。\n\n"
            "### 4. 发布上线\n提交产物。\n"
        )
        d1 = self.make_skill("multi-no", no_checklist)
        r1 = ps.scan_skill(d1)
        codes1 = {(f["severity"], f["code"]) for f in r1["findings"]}
        self.assertIn(("P2", "multi_step_no_checklist"), codes1)

        with_checklist = no_checklist.replace("multi-no", "multi-yes") + "\n- [ ] 完成第 1-4 步\n"
        d2 = self.make_skill("multi-yes", with_checklist)
        r2 = ps.scan_skill(d2)
        self.assertEqual(r2["summary"], {"P0": 0, "P1": 0, "P2": 0})

    def test_sensitive_info_detected_and_never_echoed(self):
        # Construct fake secrets dynamically so this test file contains no literal secrets.
        fake_sk = "sk-" + "live_" + "AbCdEfGhIjKlMnOpQrStUvWx123456"
        fake_pk = "-----BEGIN " + "PRIVATE KEY-----"
        fake_bearer = "Bearer " + "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"
        fake_pass = "Super" + "Secret" + "Pass2026!"
        fake_ip = "192." + "168." + "42." + "17"
        fake_path = "/Us" + "ers/" + "realdev" + "/secrets/config.yml"
        fake_email = "ops.person" + "@" + "corp-secret.cn"
        fake_phone = "139" + "8765" + "4321"

        content = (
            "---\nname: leaky-skill\ndescription: 敏感信息测试。\n---\n\n"
            "# Leaky\n\n"
            f"key: {fake_sk}\n"
            f"{fake_pk}\n"
            f"Authorization: {fake_bearer}\n"
            f"db_password={fake_pass}\n"
            f"host: {fake_ip}\n"
            f"dir: {fake_path}\n"
            f"contact: {fake_email}\n"
            f"tel: {fake_phone}\n"
        )
        skill_dir = self.make_skill("leaky-skill", content)

        # Check JSON CLI output and text CLI output both NEVER echo any secret value
        buf_json = io.StringIO()
        with redirect_stdout(buf_json):
            rc_json = ps.main([str(skill_dir), "--json"])
        json_text = buf_json.getvalue()
        self.assertEqual(rc_json, 2)

        buf_txt = io.StringIO()
        with redirect_stdout(buf_txt):
            rc_txt = ps.main([str(skill_dir)])
        plain_text = buf_txt.getvalue()
        self.assertEqual(rc_txt, 2)

        data = json.loads(json_text)
        codes = {f["code"] for f in data["findings"]}
        self.assertIn("sensitive_api_key", codes)
        self.assertIn("sensitive_private_key", codes)
        self.assertIn("sensitive_bearer_token", codes)
        self.assertIn("sensitive_hardcoded_credential", codes)
        self.assertIn("sensitive_private_ip", codes)
        self.assertIn("sensitive_local_path", codes)
        self.assertIn("sensitive_pii_email", codes)
        self.assertIn("sensitive_pii_phone", codes)

        for secret in (
            fake_sk,
            fake_pk,
            fake_bearer,
            fake_pass,
            fake_ip,
            fake_path,
            fake_email,
            fake_phone,
        ):
            self.assertNotIn(secret, json_text)
            self.assertNotIn(secret, plain_text)

    def test_placeholders_do_not_trigger_false_positives(self):
        content = (
            "---\nname: safe-placeholders\ndescription: 占位符测试。\n---\n\n"
            "# Safe Placeholders\n\n"
            "api_key=${OPENAI_API_KEY}\n"
            "Authorization: Bearer <YOUR_ACCESS_TOKEN>\n"
            "password=<YOUR_PASSWORD>\n"
            "contact: user@example.com\n"
            "phone: 13800000000\n"
            "path: /Users/yourname/project\n"
        )
        skill_dir = self.make_skill("safe-placeholders", content)
        res = ps.scan_skill(skill_dir)
        self.assertEqual(res["summary"], {"P0": 0, "P1": 0, "P2": 0})

    def test_strict_mode_exits_nonzero_on_p1(self):
        long_doc = "# Long\n\n## A\n\n" + ("行\n" * 205)
        skill_dir = self.make_skill(
            "strict-test",
            "---\nname: strict-test\ndescription: 严格模式测试。\n---\n\n# S\n\n[doc](references/a.md)\n",
            extra_files={"references/a.md": long_doc},
        )
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc_default = ps.main([str(skill_dir)])
        self.assertEqual(rc_default, 0)

        buf2 = io.StringIO()
        with redirect_stdout(buf2):
            rc_strict = ps.main([str(skill_dir), "--strict"])
        self.assertEqual(rc_strict, 2)

    def test_self_scan_skill_optimizer_passes_strict(self):
        optimizer_dir = Path(__file__).resolve().parents[1]
        res = ps.scan_skill(optimizer_dir)
        self.assertEqual(res["summary"]["P0"], 0, msg=f"Unexpected P0: {res['findings']}")
        self.assertEqual(res["summary"]["P1"], 0, msg=f"Unexpected P1: {res['findings']}")


if __name__ == "__main__":
    unittest.main()
