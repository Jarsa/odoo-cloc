# Copyright 2026 Jarsa
# License LGPL-3 or later (http://www.gnu.org/licenses/lgpl).

import secrets

TOKEN_PARAM = "odoo_cloc.webhook_token"


def migrate(cr, version):
    """Generate the webhook token on upgrade, keeping any existing one."""
    cr.execute(
        "SELECT value FROM ir_config_parameter WHERE key = %s",
        (TOKEN_PARAM,),
    )
    row = cr.fetchone()
    if row and row[0]:
        return
    cr.execute(
        """
        INSERT INTO ir_config_parameter (key, value)
        VALUES (%s, %s)
        ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value
        """,
        (TOKEN_PARAM, secrets.token_urlsafe(32)),
    )
