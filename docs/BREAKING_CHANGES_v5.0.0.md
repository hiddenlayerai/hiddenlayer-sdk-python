# Breaking API Changes: v4.x → v5.0.0

v5.0.0 changes the scan result types, and renames a field of the deprecated model cards listing, to match what the API returns. The clients, their options, every method and the model scanners stay as in v4.0.0. On the responses these changes fit, v4.0.0 raised `hiddenlayer.core.ParsingError`; code that reads the values needs the new types.

## Contents

1. [SARIF export](#sarif-export)
2. [Optional scan result fields](#optional-scan-result-fields)
3. [Model cards](#model-cards)
4. [OAuth tokens](#oauth-tokens)
5. [Migration checklist](#migration-checklist)

## SARIF export

`client.scans.results.sarif` returns the SARIF 2.1.0 log as a `dict` (`typing.Dict[str, typing.Any]`). v4.0.0 typed it as `str`, and the call raised `ParsingError`, because the API returns a JSON object. Serialize the log to write it to a file:

```python
# v4.x
sarif = client.scans.results.sarif(scan_id)
with open("scan.sarif", "w") as f:
    f.write(sarif)

# v5.0.0
import json

sarif = client.scans.results.sarif(scan_id)
with open("scan.sarif", "w") as f:
    json.dump(sarif, f)
```

## Optional scan result fields

The API leaves some fields out of a scan's results. These are now `Optional` and default to `None`:

| Type | Fields | v4.0.0 |
|---|---|---|
| `ScanDetectionV3` | `risk`, `likelihood`, `impact`, `owasp`, `cve`, `cwe`, `cwe_href` | required; a scan with a detection that left one out raised `ParsingError` |
| `ScanFileResultV3` | `end_time` (`None` while the file's scan is pending or running) | required `datetime` |

The change reaches the items of `scans.results.list_files`, whose `ScanFileResultWithComplianceV3` is a `ScanFileResultV3`, and the `file_results` of a scan report, such as the model scanner's. Check for `None` before using a value:

```python
# v4.x
for file in client.scans.results.list_files(scan_id):
    print(file.file_location, file.end_time - file.start_time)
    for detection in file.detections:
        print(detection.rule_id, ", ".join(detection.cve))

# v5.0.0
for file in client.scans.results.list_files(scan_id):
    if file.end_time is not None:
        print(file.file_location, file.end_time - file.start_time)
    for detection in file.detections:
        print(detection.rule_id, ", ".join(detection.cve or []))
```

## Model cards

`ModelCardV4.model_scan_severity` is renamed `model_scanner_severity`, the name the API returns, and its type `ModelCardV4ModelScanSeverity` is renamed `ModelCardV4ModelScannerSeverity`. v4.0.0 required the field under the old name, so `models.cards.list` raised `ParsingError`. A card with no severity has `""`, where v4.0.0's type listed `"not available"`. Importing the old type name raises `ImportError` at run time, which type checkers don't report, since `hiddenlayer` resolves its names lazily.

```python
# v4.x
from hiddenlayer import ModelCardV4ModelScanSeverity

for card in client.models.cards.list():
    severity: ModelCardV4ModelScanSeverity = card.model_scan_severity

# v5.0.0
from hiddenlayer import ModelCardV4ModelScannerSeverity

for card in client.models.cards.list():
    severity: ModelCardV4ModelScannerSeverity = card.model_scanner_severity
```

## OAuth tokens

`client.oauth2.token(...)` sends only the client ID and secret passed to it. In v4.0.0 it also sent the client's own token, so it failed with 401 `invalid_client` on a client built with a client ID and secret, and raised `ApiError` on a client built without credentials. In v5.0.0 it works on both.

## Migration checklist

- [ ] Treat the result of `scans.results.sarif` as a `dict`, and serialize it before writing it to a file.
- [ ] Handle `None` in the `ScanDetectionV3` fields `risk`, `likelihood`, `impact`, `owasp`, `cve`, `cwe` and `cwe_href`, and in `ScanFileResultV3.end_time`.
- [ ] Rename `model_scan_severity` to `model_scanner_severity`, and `ModelCardV4ModelScanSeverity` to `ModelCardV4ModelScannerSeverity`.
