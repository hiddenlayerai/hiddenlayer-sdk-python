# Breaking API Changes: v5.x → v6.0.0

v6.0.0 has one breaking change: a scan's `requested_scan_location` is optional. The same release brings back closing the clients, and changes the error a client with client credentials and the `aiohttp` extra raises when it can't reach the API for a token. Everything else stays as in v5.0.0.

## Requested scan location

`ScanModelInventoryDetailsV3.requested_scan_location`, read as `report.inventory.requested_scan_location`, is `Optional[str]`. The API leaves it out when a scan has no files, as for a model hosted by a provider such as AWS Bedrock or Microsoft Foundry, which `inventory.provider_details` identifies instead. In v5.0.0 it was a required `str`, and `scans.jobs.list` raised `hiddenlayer.core.ParsingError` on a page that included such a scan, as `scans.jobs.retrieve` and `scans.results.retrieve_summary` did for the scan itself.

```python
# v5.x
for scan in client.scans.jobs.list():
    print(scan.scan_id, scan.inventory.requested_scan_location.split("/")[-1])

# v6.0.0
for scan in client.scans.jobs.list():
    location = scan.inventory.requested_scan_location
    if location is not None:
        print(scan.scan_id, location.split("/")[-1])
```

## Closing the client

v4.0.0 removed `client.close()` and the context managers; v6.0.0 brings them back. `HiddenLayer` has `close()` and works in a `with` statement, and `AsyncHiddenLayer` has `aclose()` and works in an `async with` statement. Each closes the connections of the HTTP client the SDK created. An `httpx_client` passed to the constructor is never closed by the SDK, as in v5.x, so code that passed one only to close it can drop it:

```python
# v5.x
with httpx.Client() as http_client:
    client = HiddenLayer(httpx_client=http_client)
    client.sensors.retrieve(sensor_id)

async with httpx.AsyncClient() as http_client:
    async_client = AsyncHiddenLayer(httpx_client=http_client)
    await async_client.sensors.retrieve(sensor_id)

# v6.0.0
with HiddenLayer() as client:
    client.sensors.retrieve(sensor_id)

async with AsyncHiddenLayer() as async_client:
    await async_client.sensors.retrieve(sensor_id)
```

With the `aiohttp` extra installed, a program that closes its `AsyncHiddenLayer` no longer ends with aiohttp's `Unclosed client session` and `Unclosed connector` errors. Dropping a passed `httpx.AsyncClient` also moves every request to aiohttp, so a request that can't connect raises `httpx.ConnectTimeout` at once, not `httpx.ConnectError` after two retries.

## Token requests

A client given a client ID and secret, and no `httpx_client`, fetches its access tokens over the same connections as its other requests, where v5.x opened separate ones. With the `aiohttp` extra, `AsyncHiddenLayer` now sends its token requests through aiohttp too, so a token request that can't connect fails as the client's other requests already did: at once, with `httpx.ConnectTimeout`. v5.x raised `httpx.ConnectError` after two retries. `HiddenLayer`, and `AsyncHiddenLayer` without the extra, raise `httpx.ConnectError` as before. Catch `httpx.TransportError` to handle both.

## Migration checklist

- [ ] Handle `None` in `requested_scan_location`.
- [ ] Optionally, replace an `httpx_client` passed only to close it with `with HiddenLayer() as client:` or `async with AsyncHiddenLayer() as client:`.
- [ ] For an `AsyncHiddenLayer` with client credentials, the `aiohttp` extra and no `httpx_client`, catch `httpx.ConnectTimeout` or `httpx.TransportError` where `httpx.ConnectError` was caught.
