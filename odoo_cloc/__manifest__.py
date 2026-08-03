# Copyright 2023 Jarsa
# License LGPL-3 or later (http://www.gnu.org/licenses/lgpl).

{
    "name": "Odoo CLOC Webhook",
    "summary": """
    Add Webhook to get the Lines of Code in Odoo custom modules installed in database.
    """,
    "author": "Jarsa",
    "website": "https://www.jarsa.com",
    "license": "LGPL-3",
    "category": "Installer",
    "version": "13.0.2.0.0",
    "depends": [
        "base",
    ],
    "post_init_hook": "post_init_hook",
    "installable": True,
}
