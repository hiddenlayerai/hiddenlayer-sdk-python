---
"hiddenlayer-sdk-python-ledger": minor
---

The clients can be closed again: use one as a context manager, or call `close()` or `aclose()`

- added: `HiddenLayer.close()` and `with HiddenLayer() as client:`, and `AsyncHiddenLayer.aclose()` and `async with AsyncHiddenLayer() as client:`. Each closes the client's connections. An `httpx_client` you passed in stays open.
- fixed: with the `aiohttp` extra, a program that closes its `AsyncHiddenLayer` no longer ends with aiohttp's `Unclosed client session` and `Unclosed connector` errors. Since 4.0.0 there was no way to close it.
- changed: a client given a client ID and secret fetches its access tokens over the same connections as its other requests, where it used to open separate ones. With the `aiohttp` extra, aiohttp now sends those requests too.
