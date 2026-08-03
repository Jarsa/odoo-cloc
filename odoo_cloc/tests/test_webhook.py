# Copyright 2026 Jarsa
# License LGPL-3 or later (http://www.gnu.org/licenses/lgpl).

import importlib.util
from pathlib import Path

from odoo.tests.common import HttpCase, TransactionCase, tagged
from odoo.tools import config

TOKEN_PARAM = "odoo_cloc.webhook_token"
MIGRATION = Path(__file__).resolve().parents[1] / "migrations" / "19.0.2.0.0" / "post-migration.py"


def _load_migrate():
    spec = importlib.util.spec_from_file_location("odoo_cloc_post_migration", MIGRATION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.migrate


@tagged("post_install", "-at_install")
class TestClocWebhook(HttpCase):
    def _call_webhook(self, **params):
        url = "http://127.0.0.1:%s/odoo_cloc/webhook/" % config["http_port"]
        payload = {"jsonrpc": "2.0", "method": "call", "params": params}
        return self.opener.post(url, json=payload, timeout=30).json()

    def _get_token(self):
        return self.env["ir.config_parameter"].sudo().get_param(TOKEN_PARAM)

    def test_token_generated_on_install(self):
        self.assertTrue(self._get_token())

    def test_webhook_without_token_denied(self):
        response = self._call_webhook()
        self.assertIn("error", response)
        self.assertNotIn("result", response)

    def test_webhook_wrong_token_denied(self):
        response = self._call_webhook(token="wrong-token")
        self.assertIn("error", response)
        self.assertNotIn("result", response)

    def test_webhook_valid_token(self):
        response = self._call_webhook(token=self._get_token())
        self.assertNotIn("error", response)
        self.assertIsInstance(response["result"], dict)
        self.assertNotIn("odoo_cloc", response["result"])

    def test_webhook_with_versions(self):
        response = self._call_webhook(token=self._get_token(), with_versions=True)
        self.assertNotIn("error", response)
        result = response["result"]
        self.assertIn("modules", result)
        self.assertIn("base", result["versions"])


class TestClocTokenMigration(TransactionCase):
    def _get_token_sql(self):
        self.env.cr.execute(
            "SELECT value FROM ir_config_parameter WHERE key = %s",
            (TOKEN_PARAM,),
        )
        row = self.env.cr.fetchone()
        return row and row[0]

    def test_migration_generates_token(self):
        self.env.cr.execute(
            "DELETE FROM ir_config_parameter WHERE key = %s",
            (TOKEN_PARAM,),
        )
        _load_migrate()(self.env.cr, None)
        self.assertTrue(self._get_token_sql())

    def test_migration_keeps_existing_token(self):
        self.env.cr.execute(
            """
            INSERT INTO ir_config_parameter (key, value)
            VALUES (%s, 'pre-existing-token')
            ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value
            """,
            (TOKEN_PARAM,),
        )
        _load_migrate()(self.env.cr, None)
        self.assertEqual(self._get_token_sql(), "pre-existing-token")
