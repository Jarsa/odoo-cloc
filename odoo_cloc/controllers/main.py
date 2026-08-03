# Copyright 2023 Jarsa
# License LGPL-3 or later (http://www.gnu.org/licenses/lgpl).

from odoo import http
from odoo.exceptions import AccessDenied
from odoo.http import request
from odoo.tools import consteq
from odoo.tools.cloc import Cloc


class WebhookCloc(http.Controller):
    @http.route("/odoo_cloc/webhook/", type="jsonrpc", auth="public", csrf=False)
    def _process_cloc(self, with_versions=False, token=None):
        expected_token = request.env["ir.config_parameter"].sudo().get_param("odoo_cloc.webhook_token")
        if not (expected_token and isinstance(token, str) and consteq(token, expected_token)):
            raise AccessDenied()
        cloc = Cloc()
        cloc.count_database(request.db)
        code = cloc.code
        code.pop("odoo_cloc", None)
        if not with_versions:
            return code
        installed = (
            request.env["ir.module.module"]
            .sudo()
            .search_read(
                [("state", "=", "installed")],
                ["name", "latest_version"],
            )
        )
        versions = {m["name"]: m["latest_version"] for m in installed}
        return {"modules": code, "versions": versions}
