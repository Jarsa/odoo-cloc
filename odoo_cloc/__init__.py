# Copyright 2023 Jarsa
# License LGPL-3 or later (http://www.gnu.org/licenses/lgpl).

import secrets

from . import controllers

TOKEN_PARAM = "odoo_cloc.webhook_token"


def post_init_hook(env):
    """Generate the webhook token on install if it does not exist."""
    icp = env["ir.config_parameter"].sudo()
    if not icp.get_param(TOKEN_PARAM):
        icp.set_param(TOKEN_PARAM, secrets.token_urlsafe(32))
