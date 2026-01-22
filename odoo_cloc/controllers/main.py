# Copyright 2023 Jarsa
# License LGPL-3 or later (http://www.gnu.org/licenses/lgpl).

from odoo import http
from odoo.tools.cloc import Cloc
from odoo.http import request


class WebhookCloc(http.Controller):
    @http.route("/odoo_cloc/webhook/", type="jsonrpc", auth="public", csrf=False)
    def _process_cloc(self):
        cloc = Cloc()
        cloc.count_database(request.db)
        code = cloc.code
        code.pop("odoo_cloc", None)
        return code
