# Odoo CLOC Webhook

Expose the endpoint `/odoo_cloc/webhook/` (JSON-RPC, public auth) to get the
lines of code of the custom modules installed in the database, as counted by
the standard Odoo `Cloc` tool.

## Authentication (mandatory token)

The webhook always requires a token. Any request without a token, or with a
token that does not match, is rejected with `AccessDenied`.

- On **install**, a random token is generated automatically and stored in the
  system parameter `odoo_cloc.webhook_token`.
- On **upgrade**, the migration script generates the token only if it does not
  exist yet; an already configured token is never overwritten.
- To consult (or change) the token go to
  *Settings → Technical → Parameters → System Parameters* and look for the key
  `odoo_cloc.webhook_token`.

## Usage

```bash
curl -s https://customer.example.com/odoo_cloc/webhook/ \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc": "2.0", "method": "call",
       "params": {"token": "<webhook token>", "with_versions": true}}'
```

- Without `with_versions` the result is `{module_name: lines_of_code}`.
- With `with_versions: true` the result is
  `{"modules": {module_name: lines_of_code}, "versions": {module_name: installed_version}}`
  (versions of **all** installed modules).
