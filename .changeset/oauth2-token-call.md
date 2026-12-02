---
"hiddenlayer-sdk-python-ledger": patch
---

`client.oauth2.token(...)` returns an access token whatever credentials the client was built with

- fixed: `client.oauth2.token(...)` no longer sends the client's own token. On a client built with a client ID and secret it used to fail with 401 `invalid_client`. On a client built without credentials it used to raise an `ApiError`, and it now works too.
