# Changelog

## 7.0.0

### Major Changes

- [#322](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/322) [`810e165`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/810e165102a8f1e06b1b5470872078b7c8ec679e) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification
  
  - added: client.compliance.projects.list query parameter alias
  - added: client.compliance.projects.list query parameter risk_level
  - added: client.compliance.projects.create body field is_default
  - added: client.compliance.projects.update body field is_default
  - added: client.compliance.rule_sets.create body field establish_as_baseline
  - added: client.compliance.rule_sets.update body field establish_as_baseline
  - added: client.compliance.rule_sets.settings.get header parameter If-None-Match
  - added: client.compliance.rule_sets.settings.update header parameter If-Unmodified-Since
  - added: response type GetProjectItem field is_default (`boolean`), returned by client.compliance.projects.get and 1 more
  - removed: client.compliance.projects.list query parameter q
  - removed: client.compliance.projects.create body field assets
  - removed: client.compliance.projects.create body field tags
  - removed: client.compliance.projects.update body field assets
  - removed: client.compliance.projects.update body field tags
  - removed: client.compliance.rule_sets.list query parameter q
  - removed: client.compliance.rule_sets.create body field created_at
  - removed: client.compliance.rule_sets.create body field created_by
  - removed: client.compliance.rule_sets.create body field is_editable
  - removed: client.compliance.rule_sets.create body field is_established
  - removed: client.compliance.rule_sets.create body field modified_at
  - removed: client.compliance.rule_sets.create body field modified_by
  - removed: client.compliance.rule_sets.update body field created_at
  - removed: client.compliance.rule_sets.update body field created_by
  - removed: client.compliance.rule_sets.update body field is_editable
  - removed: client.compliance.rule_sets.update body field is_established
  - removed: client.compliance.rule_sets.update body field modified_at
  - removed: client.compliance.rule_sets.update body field modified_by
  - removed: client.compliance.rule_sets.settings.update header parameter If-Match
  - removed: enum type TriageSeverity
  - removed: response type GetProjectItem field assets, returned by client.compliance.projects.get and 1 more
  - removed: response type GetProjectItem field tags, returned by client.compliance.projects.get and 1 more
  - changed: client.compliance.projects.list query parameter limit type `Limit` → `integer`
  - changed: client.compliance.projects.create body field risk_level type `union` → `ProjectRiskLevel`
  - changed: client.compliance.projects.update body field risk_level type `union` → `ProjectRiskLevel`
  - changed: client.compliance.projects.delete path parameter id type `string(uuid)` → `union`
  - changed: client.compliance.rule_sets.create body field description no longer required
  - changed: client.compliance.rule_sets.create request body type `RuleSetDetails` → `RuleSetRequest`
  - changed: client.compliance.rule_sets.update body field description no longer required
  - changed: client.compliance.rule_sets.update request body type `RuleSetDetails` → `RuleSetRequest`
  - changed: client.compliance.rule_sets.settings.list query parameter overlay type `string` → `SettingsOverlay`
  - changed: client.compliance.rule_sets.settings.get query parameter overlay type `string` → `SettingsOverlay`
  - changed: client.triage.issues.list query parameter severity type `array<TriageSeverity>` → `array<ThreatLevel>` (beta)
  - changed: client.triage.issues.update body field severity type `TriageSeverity` → `ThreatLevel` (beta)
  - changed: client.compliance.projects.get returns `compliance/projects:GetProjectsResponse` → `GetProjectItem`
  - changed: client.compliance.projects.delete returns `none` → `map<string, any>`
  - changed: client.compliance.rule_sets.create returns `GetRuleSetItem` → `RuleSetId`
  - changed: client.compliance.rule_sets.update returns `none` → `RuleSetId`
  - changed: client.compliance.rule_sets.delete returns `none` → `map<string, any>`
  - changed: client.compliance.rule_sets.settings.create returns `SettingsId` → `UpsertRuleSetSettingsResult`
  - changed: client.compliance.rule_sets.settings.update returns `none` → `UpsertRuleSetSettingsResult`
  - changed: client.compliance.rule_sets.settings.delete returns `none` → `map<string, any>`
  - changed: response type GetProjectItem extended types ProjectAlias, ProjectId → ProjectId, returned by client.compliance.projects.get and 1 more
  - changed: response type GetProjectItem field created_by type `optional<nullable<string>>` → `optional<string>`, returned by client.compliance.projects.get and 1 more
  - changed: response type GetProjectItem field escalation_details type `optional<ProjectDetailsEscalationDetails>` → `ProjectDetailsEscalationDetails`, returned by client.compliance.projects.get and 1 more
  - changed: response type GetProjectItem field modified_by type `optional<nullable<string>>` → `optional<string>`, returned by client.compliance.projects.get and 1 more
  - changed: response type GetProjectItem field risk_level type `optional<ProjectDetailsRiskLevel>` → `optional<ProjectRiskLevel>`, returned by client.compliance.projects.get and 1 more
  - changed: response type GetProjectItem field project_alias type `optional<string>` → `string`, returned by client.compliance.projects.get and 1 more
  - changed: response type InteractionEvaluationDetection field risk_level type `TriageSeverity` → `ThreatLevel`, returned by client.runtime.evaluate_interaction
  - changed: response type InteractionEvaluationOutcome field action type `InteractionEvaluationOutcomeAction` → `RuntimeAction`, returned by client.runtime.evaluate_interaction
  - changed: response type PolicyPack field settings type `list<SettingsDetailsWithSchema>` → `list<SettingsDetails>`, returned by client.governance.policy_packs.create and 2 more (beta)
  - changed: response type RuleSetDetails extended types Tags → none, returned by client.compliance.rule_sets.create and 2 more
  - changed: response type RuleSetDetails field created_by type `optional<nullable<string>>` → `optional<string>`, returned by client.compliance.rule_sets.create and 2 more
  - changed: response type RuleSetDetails field modified_by type `optional<nullable<string>>` → `optional<string>`, returned by client.compliance.rule_sets.create and 2 more
  - changed: response type RuleSetDetails field tags type `optional<map<string, string>>` → `map<string, string>`, returned by client.compliance.rule_sets.create and 2 more
  - changed: response type RuleSetSettingsIdCollection field settings type `optional<list<RuleSetSettingsIdCollectionSettingsItem>>` → `list<RuleSetSettingsIdCollectionSettingsItem>`, returned by client.compliance.rule_sets.create and 2 more
  - changed: response type TriageIssue field severity type `TriageSeverity` → `ThreatLevel`, returned by client.triage.issues.get and 3 more (beta)
  - changed: response type TriageSeverityCount field severity type `TriageSeverity` → `ThreatLevel`, returned by client.triage.reports.list (beta)

### Minor Changes

- [#321](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/321) [`49735de`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/49735dedf450d9c6d6d2c5a7fd527cbf2f4d2fbc) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification
  
  - changed: client.scans.upload.start body field model_name no longer required
  - changed: client.scans.upload.start body field model_version no longer required

- [#323](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/323) [`e2e934f`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e2e934fb9fd28585478e7c74f7024cfe66bd64ff) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification
  
  - added: response type SsoIntegrationSamlV2 field request_signing (`SsoIntegrationRequestSigning`), returned by client.sso_integrations.create and 3 more

- [#324](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/324) [`09a0d11`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/09a0d11b0b837a52a3b98d47fcf69d01b2f022d6) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification
  
  - added: GET /supply-chain/v3/scans/{scan_id} parameter Accept member APPLICATION_JSON

- [#326](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/326) [`d4a261d`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/d4a261d56993fbf25c5c13e5a1008a019418c76a) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification
  
  - added: client.reporting.runtime_security.interactions.traffic.timeseries
  - added: client.reporting.runtime_security.detections.by_rule
  - added: client.reporting.runtime_security.detections.threat_levels.timeseries
  - added: client.reporting.runtime_security.interactions.top_tools
  - added: client.reporting.runtime_security.interactions.traffic.control_actions.timeseries
  - added: client.reporting.runtime_security.interactions.top_requesters_by_detection
  - added: client.reporting.runtime_security.interactions.top_models
  - added: client.reporting.runtime_security.projects
  - added: client.compliance.project_searches.create
  - added: client.governance.detection_rules.list
  - added: client.governance.detection_rules.create
  - added: client.governance.detection_rules.get
  - added: client.governance.detection_rules.update
  - added: client.governance.detection_rules.delete
  - added: client.detection.interactions.create
  - added: client.detection.saved_queries.list
  - added: client.detection.saved_queries.create
  - added: client.detection.saved_queries.get
  - added: client.detection.saved_queries.update
  - added: client.detection.saved_queries.delete
  - added: client.detection.interaction_searches.create
  - added: client.detection.session_searches.create
  - added: client.detection.sessions.get
  - changed: client.compliance.rule_sets.settings.list no longer deprecated
  - changed: client.governance.policy_packs.list no longer beta
  - changed: client.governance.policy_packs.create no longer beta
  - changed: client.governance.policy_packs.recommendations no longer beta
  - changed: client.governance.policy_packs.get no longer beta
  - changed: client.governance.policy_packs.update no longer beta
  - changed: client.governance.policy_packs.delete no longer beta
  - changed: client.governance.rule_packs.list no longer beta
  - changed: client.interactions.analyze now deprecated
  - changed: client.prompt_analyzer.create now deprecated

- [#329](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/329) [`c0e4474`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/c0e4474fa02ac6396836c18e9381a8d8a650e343) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification
  
  - added: response type InteractionEvaluationProjectContext field policy_pack_id (`string`), returned by client.runtime.evaluate_interaction

### Patch Changes

- [#319](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/319) [`ae806f0`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/ae806f05a169ae47494060c22e6d106cb553d0e5) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification

- [#320](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/320) [`4c81bb0`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/4c81bb04871b37208a0e15f85ff69bb81520059e) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification

- [#325](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/325) [`faa1bf6`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/faa1bf6bd9d21b839202b33672631ea65159ba35) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification

- [#327](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/327) [`13babf6`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/13babf68d3dba7944553ec3716f13563dcc6058a) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification

- [#328](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/328) [`abea341`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/abea3413af67f270de4d686a319d90f35d8115e2) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification

## 6.0.0

### Major Changes

- [#318](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/318) [`bc89738`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/bc89738e87f641631855803c90c148183dc1ceef) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification
  
  - changed: response type ScanModelInventoryDetailsV3 field requested_scan_location type `string` → `optional<string>`, returned by client.scans.jobs.list and 2 more

### Minor Changes

- [#317](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/317) [`a3ff257`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/a3ff257879731e4b01caf2ec69b67a9b8b63a54d) Thanks [@hl-dbohling](https://github.com/hl-dbohling)! - The clients can be closed again: use one as a context manager, or call `close()` or `aclose()`
  
  - added: `HiddenLayer.close()` and `with HiddenLayer() as client:`, and `AsyncHiddenLayer.aclose()` and `async with AsyncHiddenLayer() as client:`. Each closes the client's connections. An `httpx_client` you passed in stays open.
  - fixed: with the `aiohttp` extra, a program that closes its `AsyncHiddenLayer` no longer ends with aiohttp's `Unclosed client session` and `Unclosed connector` errors. Since 4.0.0 that took passing in, and closing, your own `httpx_client`.
  - changed: a client given a client ID and secret fetches its access tokens over the same connections as its other requests, where it used to open separate ones. With the `aiohttp` extra, aiohttp now sends those requests too, so one that can't connect fails as the client's other requests already do with the extra: at once with `httpx.ConnectTimeout`, where it used to raise `httpx.ConnectError` after two retries.

## 5.0.0

### Major Changes

- [#301](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/301) [`ae95ce7`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/ae95ce7290fd86582366a19187f76f06c365071a) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Scan result types match what the API returns: the SARIF export is a dict, and detection and file result fields the API can leave out are optional
  
  - changed: `client.scans.results.sarif` returns the SARIF 2.1.0 log as `typing.Dict[str, typing.Any]` instead of `str`. It used to fail to parse the response.
  - changed: the `ScanDetectionV3` fields `risk`, `likelihood`, `impact`, `owasp`, `cve`, `cwe` and `cwe_href` are `Optional` and default to `None`. Reading a scan whose detection left one out used to fail.
  - changed: `ScanFileResultV3.end_time` is `Optional[datetime]`. It is `None` while a file's scan is pending or running.

### Minor Changes

- [#297](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/297) [`583d139`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/583d139905ec4a46d0275f8a91dddff9ac6f1862) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification
  
  - added: client.compliance.projects.list query parameter detection_count_start_at

- [#300](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/300) [`f42e10a`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/f42e10aabb4b20b94b451ef5c5fb0a3f15e9ec41) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification
  
  - added: enum type RedTeamSessionNotMeasuredReason member CLIENT_TIMEOUT (beta)

### Patch Changes

- [#295](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/295) [`a49968c`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/a49968c9b3d2328e008851c984ed3bbbc4a264ef) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification

- [#296](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/296) [`ef859fc`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/ef859fc1112488c1b8857f62c422f33b27598f4b) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification

- [#298](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/298) [`1b60d52`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/1b60d5239b6d33d4ed860a79844251260ee1d3c9) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generator updates
  
  - generator: fernapi/fern-python-sdk 5.42.1 → 5.42.4

- [#299](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/299) [`d72e776`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/d72e776339629f119290f62a2f6b4ea32589b3ac) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification

- [#310](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/310) [`95b717a`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/95b717a373e05d3306f83d679a8c064b6c7327c3) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generator updates
  
  - generator: fernapi/fern-python-sdk 5.42.4 → 5.42.6

- [#312](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/312) [`f882843`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/f8828434cc13a6e7d3e12133b55656a22ec98d34) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification

- [#314](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/314) [`56ba466`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/56ba4665631ee24fbf0dd6ab0b0c3d8f50959b2a) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generator updates
  
  - generator: fernapi/fern-python-sdk 5.42.6 → 5.42.8

- [#311](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/311) [`8a43d23`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/8a43d23513c81b3dd3bec9ba545aeb2920116517) Thanks [@hl-dbohling](https://github.com/hl-dbohling)! - `client.oauth2.token(...)` returns an access token whatever credentials the client was built with
  
  - fixed: `client.oauth2.token(...)` no longer sends the client's own token. On a client built with a client ID and secret it used to fail with 401 `invalid_client`. On a client built without credentials it used to raise an `ApiError`, and it now works too.

## 4.0.0

### Major Changes

- [#292](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/292) [`19e9a65`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/19e9a65661eb6f28c9d00757afb571a312f3321b) Thanks [@hl-dbohling](https://github.com/hl-dbohling)! - Generate the SDK with Fern. The package name, the `HiddenLayer` and `AsyncHiddenLayer` clients, their environment variables, the model and community scanners and the red team sessions stay; Python 3.10 is now the minimum, `bearer_token` becomes `token`, response types are named after the API's schemas, errors derive from `ApiError`, per-request options move into `request_options`, `scans.jobs.list` and `sensors.query` return pagers, and every public API in the specification is now covered. [docs/BREAKING_CHANGES_v4.0.0.md](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/blob/main/docs/BREAKING_CHANGES_v4.0.0.md) lists every change.

### Patch Changes

- [#293](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/pull/293) [`c2b5dc6`](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/c2b5dc63e9b56efce517754cca8b5a57303e2856) Thanks [@hiddenlayer-opensource-exporter](https://github.com/apps/hiddenlayer-opensource-exporter)! - Generated from the API specification

## 3.10.0 (2026-09-09)

[Full diff](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.9.0...v3.10.0)


### Features

* **scans:** add scan summary and paginated file results endpoints ([#274](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/274)) ([db50a81](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/db50a81c7f2828208cc1b747d7cd2c6e3de09fe3))


### Bug Fixes

* **ci:** use RELEASE_PLEASE_TOKEN for auto-approve ([#250](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/250)) ([b866fa9](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/b866fa9ca06f59205017a64b0abb01b002daae33))
* **scans:** fetch scan results via summary polling and paginated file reads ([#275](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/275)) ([32d6312](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/32d6312c7cf2291b86ad473103b95d037e482339))
* **scans:** preserve aliased fields when assembling scan reports ([#276](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/276)) ([395f5ad](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/395f5ad63d178de73ecab710fd792410273a2321))


### Reverts

* restore CHANGELOG entries and generated-file alignment (reverts [#271](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/271)) ([#272](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/272)) ([8c5a995](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/8c5a9958e7fa4ab11b8ef7cfcb31d999732389c0))

## 3.9.0 (2026-08-10)

[Full diff](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.8.0...v3.9.0)


### Features

* **scans:** add MITRE Atlas tactic/technique pairs to scan summaries ([7bfb80e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/7bfb80e6220e401e10b05c05e550d257196f5a3e))
* **assets:** expose v2 AI Asset Inventory API ([b4aa81e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/b4aa81e2315da43dccd70f7a39b433f4eac52dbb))
* **assets:** scope integration_id to discovered relationships, add ASSIGNED_TO ([087ad00](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/087ad007a98147216dc481388c9462f12d40daf1))
* **runtime:** add effective_action_count, deprecate integration-limited counts ([3654047](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/365404768b647d0188e0bb544d403ceceb821670))
* **runtime:** qualify action concepts, deprecate unqualified names ([9c709ac](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/9c709ac2e071baa6978dc547498814da8d3e9fe1))
* **runtime:** remove beta label from v2 endpoints ([58f8cd5](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/58f8cd5b31a8f8768f9c0d3dd85c517a324c1f5f))
* **scans:** add file upload endpoints ([60fe7d4](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/60fe7d4f6d66e4c7d0d2a9cf5d95f8ce11736c6f))


### Bug Fixes

* **assets:** align relationship docs with merged server behavior ([977f0db](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/977f0db81c133696f5f689b1c324cfbc5d07c627))
* resolve unicode filename regression ([cc3026e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/cc3026e5dcdeab2c75b7574bd59a3a8b1afc35cf))
* **types:** avoid type-checker errors on params with additional properties ([47f06d0](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/47f06d054b14d89dae1e661286a86c431355b4f0))
* warn on beta endpoints with path parameters ([#208](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/208)) ([b0af129](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/b0af12979805ecb7a18bbb843077d9b3c9257fe3))


### Documentation

* define scope and length boundaries for endpoint descriptions ([3fd9115](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/3fd91157106804b07e535de2f6370cf61730b16c))
* **runtime:** document control action alongside policy outcome ([adcb019](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/adcb019c4ac5cf522bd37f9bb1105c13c508f563))

## 3.8.0 (2026-06-24)

Full Changelog: [v3.7.1...v3.8.0](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.7.1...v3.8.0)

### Features

* **api:** api update ([4fd0d62](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/4fd0d62737e1273a0558bf66017fa054e39d1f87))
* **api:** api update ([c53a283](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/c53a2836f987b7dac46aa1c5677a945f45d21c2a))
* **api:** api update ([67dccee](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/67dcceea5e111f16a30688efb33bc0e0f06ca12c))
* **api:** api update ([8f00ab1](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/8f00ab1201dcda0488ca47abcf4cd4a2d4718da7))
* **api:** api update ([e612915](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e6129151ba357559bb291bfe0dc6a3d3e81f3dff))
* **red-team:** forward all start_session params and drop hardcoded defaults ([#206](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/206)) ([45ee409](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/45ee40985d82db175e48140c2a82b9713ea8a83c))


### Bug Fixes

* **client:** add missing f-string prefix in file type error message ([3405322](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/3405322c1f1b379b50d464842607bdfa8c3c080f))


### Chores

* **internal:** codegen related update ([bb8153f](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/bb8153fc39bdb5dfc962908caad4e3eaeb9fd249))
* regenerate beta endpoint registry [skip ci] ([89009da](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/89009dab82686744fb693a7e47de13c01ac9909e))
* regenerate beta endpoint registry [skip ci] ([c08dc03](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/c08dc0341664260b09dc40e021e5c4fba0a00cf7))


### Documentation

* **examples:** add red team evaluation notebooks ([#205](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/205)) ([5a1229b](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/5a1229b5cf3930e3a0b1665d97fdb4ea134b83da))

## 3.7.1 (2026-05-14)

Full Changelog: [v3.7.0...v3.7.1](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.7.0...v3.7.1)

### Bug Fixes

* **red_team_session:** fix red team sessions failing with "invalid UUID length: 0" when prompt_set_id is not provided ([#198](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/198)) ([5e3c85e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/5e3c85e57482ffeda2011b8f7c65a67efe0a084d))

## 3.7.0 (2026-05-07)

Full Changelog: [v3.6.0...v3.7.0](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.6.0...v3.7.0)

### Features

* **api:** Add Runtime Security evaluation endpoints for real-time request and response analysis ([d974153](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/d97415346f44c347c013408a4552524e2def0eb6))
* **client:** Support setting custom request headers via environment variables ([8087cc1](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/8087cc193f18244f48ce846c05d91df6e895f472))


### Bug Fixes

* **client:** Use correct field name format for multipart file arrays ([62a51d1](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/62a51d195f6e46948c4512ad8627d05435bdda6e))


### Performance Improvements

* **client:** Optimize file structure copying in multipart requests ([2f7a1e3](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/2f7a1e3322b9c05a8dbbeec9c5843e6f271b38b8))

## 3.6.0 (2026-04-14)

Full Changelog: [v3.5.0...v3.6.0](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.5.0...v3.6.0)

### Features

* add beta instability warnings for unstable SDK methods ([#186](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/186)) ([e56488a](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e56488a532201b4f6cc46c5a0be68a45614b1734))
* **api:** add runtime security evaluations endpoints ([2433787](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/2433787d248b222da7a077b2ef1efd54f5116f7e))
* **api:** api update ([6b894b8](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/6b894b89ab4cef087e0fc7df4a62913c4b1b1710))
* **api:** api update ([dd91242](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/dd912420f1d2e8574454cdfa754f4817b7a2423e))
* **api:** api update ([825a274](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/825a2742d0b674b392e37c99be54c576ff9be34c))
* **api:** api update ([c43deaa](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/c43deaa74339cc7f3f70cb4b5e26c027fe975896))
* **api:** api update ([716c68c](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/716c68cef3e9ae8d15631d417335c3f387bedc72))
* **api:** api update ([98a52fa](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/98a52fad11b3e42b9b576738601743f59ad8752d))
* **api:** finalize runtime security endpoints ([e83726c](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e83726c4a62ede87be9222e1f3acbbd0c27e1f99))
* **internal:** implement indices array format for query and form serialization ([05135c2](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/05135c262a3688319bfd7508452b1c101d9901c4))


### Bug Fixes

* **beta:** harden CI tests against codegen churn ([#191](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/191)) ([8f85aec](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/8f85aec226a6a7278aa388d30f74d7735031b9cb))
* **client:** preserve hardcoded query params when merging with user params ([90ad63a](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/90ad63ae4aea92158416a5e1101a3d0496a20646))
* correct async method indentation in beta warning patcher ([2af3e63](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/2af3e6358565aaca1a3b3069868f2af090db7f92))
* **deps:** bump minimum typing-extensions version ([53b0b0e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/53b0b0edfaf7a7dea0b097333fac0ecdc9a16bcb))
* ensure file data are only sent as 1 parameter ([1ea7561](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/1ea756124f32f0f49ba9d73bcdc2c4d63931c649))
* **pydantic:** do not pass `by_alias` unless set ([86f9db3](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/86f9db32c94ff8358bf294f14a54a460d1d7444b))
* sanitize endpoint path params ([ea53526](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/ea5352653b0708eaa5f495a598cdf19935d26fac))
* **tests:** correct setup of OAuth 2 Client Credentials tests ([b3887a1](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/b3887a1e39f05e01d5e16c768ef96ac6ca6e98ed))


### Chores

* **ci:** skip lint on metadata-only changes ([803a48b](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/803a48bed50ae657bfe8efdbfce86969d57ac96d))
* **ci:** skip uploading artifacts on stainless-internal branches ([e901a9f](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e901a9f5a6af3b5650d0002b9dd18b7ba954c38d))
* **deps:** bump actions/setup-node from 4 to 6 ([5abc090](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/5abc090fa35bc1efd1422cd8455aa369fed72fc4))
* **deps:** bump github/codeql-action from 4.32.6 to 4.35.1 ([6715471](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/67154712c4497ee3d90fea9aa9632d2ad6fa763d))
* **deps:** bump step-security/harden-runner from 2.15.1 to 2.16.1 ([58738e5](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/58738e54c1dd7cfe4b710e0cc75a246598c6b9f7))
* **internal:** codegen related update ([e2b17fd](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e2b17fd099188441b0d296a1a745a930f9953665))
* **internal:** tweak CI branches ([535faac](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/535faacf763992576b28266f92e226be1f07fb09))
* **internal:** update gitignore ([bf2dcbe](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/bf2dcbe99c112ab5869ecff719ae66c93cacfc15))
* patch beta warnings [skip ci] ([ff2ae92](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/ff2ae92be61ae0838e24d28632e38aa024ad28cb))
* regenerate beta endpoint registry [skip ci] ([5aded1f](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/5aded1f3c1b0aa3bc4ae76137faf6987a71c0db2))
* regenerate beta endpoint registry [skip ci] ([126b13e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/126b13ea66294a7c1a2d31e8edfcd336552b245e))
* regenerate beta endpoint registry [skip ci] ([24d568e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/24d568e9fc74b6a0c044ea9a74120e4504fe1b16))
* remove stale version comments from SHA-pinned actions ([#184](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/184)) ([cf07e32](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/cf07e322e7b4674fe3ef622e491278b0346e5e7e))


### Documentation

* **readme:** add Beta APIs section ([#185](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/185)) ([b1381e3](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/b1381e389f6e7ee59ba51ff00ce84b4a43f97c35))


### Refactors

* **client:** move beta warnings to _prepare_options interceptor ([#190](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/190)) ([893ee22](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/893ee22fdda949ebab80d66d70b99accb79aded2))
* **types:** use `extra_items` from PEP 728 ([e5ee89f](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e5ee89fccbefe680538b8b3b06871dfba90d1474))

## 3.5.0 (2026-03-03)

Full Changelog: [v3.4.0...v3.5.0](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.4.0...v3.5.0)

### Features

* **api:** api update ([9eea54c](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/9eea54c2eb2727e95426a560d3df0835f7b7111c))
* **api:** api update ([f141896](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/f141896accb0dd56c58ee9d1cc4f81efd30d25d0))
* **api:** api update ([92f2618](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/92f26183853e9a3e540c10647520955e9d5908f0))
* **api:** api update ([16f2a69](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/16f2a6965558821b0a15448aa53b0feb49098b0c))
* **api:** api update ([b98638e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/b98638ef2650e5f5562fc04d7a441005a10d4486))
* **api:** api update ([f08f968](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/f08f968be5fe2be22924a77d7ccf61c65e6f1ccb))


### Chores

* **internal:** add request options to SSE classes ([33b7597](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/33b7597bc7a36847f70dc26ebc2dfcccd6a3d15c))
* **internal:** make `test_proxy_environment_variables` more resilient ([5d82965](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/5d82965da2550879002ffacc2b116ae9e241de3f))
* **internal:** make `test_proxy_environment_variables` more resilient to env ([31ee619](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/31ee61956ce172605b9fe9a386b4123fca590b78))
* **internal:** remove mock server code ([9579dbc](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/9579dbc6e8d484a84b628c2513b8d5cc12bfc19b))
* update mock server docs ([5af4adc](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/5af4adc0dba02208929639010a9513da98d45339))


### Documentation

* add RedTeamSessions to API reference ([#176](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/176)) ([587ac08](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/587ac0868a82a6a25dc02a9639edd159fe2cb7e2))

## 3.4.0 (2026-02-14)

Full Changelog: [v3.3.0...v3.4.0](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.3.0...v3.4.0)

### Features

* **api:** api update ([a1c0278](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/a1c0278363b3be694895f157bab4da233de753bb))
* **api:** api update ([4b1ef5b](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/4b1ef5b5c16dd67e5a7756acf871acae5f11512a))


### Bug Fixes

* **client/oauth:** send grant_type in request body per RFC 6749 ([#173](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/173)) ([2b4c58d](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/2b4c58dc1fb3ad586e9a8fab90f3b900f59446c0))


### Chores

* format all `api.md` files ([829c616](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/829c616b17455c59641976e0c29702dfbba50e8e))
* **internal:** bump dependencies ([bfb6489](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/bfb6489bb4b627f40fcf62c8ff06bd5946882b5b))
* **internal:** fix lint error on Python 3.14 ([e83496c](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e83496cc463b59eabd0e415d657fed751365b9f4))

## 3.3.0 (2026-02-04)

Full Changelog: [v3.2.2...v3.3.0](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.2.2...v3.3.0)

### Features

* **api:** api update ([06710f4](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/06710f478124281d55a4eb64af67b8de21610872))
* **api:** api update ([231de87](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/231de87241982efa3ea2ba7b9a9c784c79f8028a))
* **api:** api update ([6fba9a3](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/6fba9a328358bf0d2b8d3f33d8dc4051cd38d878))
* **api:** api update ([c9f395b](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/c9f395b31376da8d2799bf5bcaa785065e821f18))
* **client:** add custom JSON encoder for extended type support ([e108e39](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e108e39cbf807e7d690f1c72ac32229b2269962a))


### Bug Fixes

* **client/oauth:** send grant_type in the right location ([b9898e2](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/b9898e2e643c4725178c7fbb0cac4baabc96d0bd))


### Chores

* **ci:** upgrade `actions/github-script` ([3b4df21](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/3b4df21b705214ad6246aa0be2fcc75d8e7e5a7f))
* configure Dependabot to target next branch ([#165](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/165)) ([71dc626](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/71dc626806e43c668f112ff65dc21a47676bc8cb))
* **internal:** update `actions/checkout` version ([4aaddb5](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/4aaddb537aa2187a7ef0388ea43e61042ab61f29))

## 3.2.2 (2026-01-14)

Full Changelog: [v3.2.1...v3.2.2](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.2.1...v3.2.2)

### Features

* **client:** add support for binary request streaming ([26da19b](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/26da19b273d4955338b7243caf3f2d7b4087c2d4))

## 3.2.1 (2026-01-09)

Full Changelog: [v3.2.0...v3.2.1](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.2.0...v3.2.1)

### Bug Fixes

* **types:** allow pyright to infer TypedDict types within SequenceNotStr ([edaab09](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/edaab09f6ae593763951d5167ea9bd3296917a8d))
* use async_to_httpx_files in patch method ([d19fe1b](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/d19fe1bb26b29e5d524ff1ed2604f364dc101411))


### Chores

* add missing docstrings ([a003642](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/a003642e26bbbb022dc14fc8904496ddfdea6a92))
* **deps:** mypy 1.18.1 has a regression, pin to 1.17 ([38c130d](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/38c130d0a716a10c3e2c210a1ae8754b25be4096))
* **internal:** add `--fix` argument to lint script ([c64b851](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/c64b851f4ca661550ecc8177f3713e2f1044be51))
* **internal:** add missing files argument to base client ([b02afa8](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/b02afa86a0292e7af08f187afec2b962c9bb91e9))
* **internal:** codegen related update ([6ad2609](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/6ad260961a7da75a7052b7692b3d952399efb214))
* update lockfile ([79a938e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/79a938eb5e985ee98181a489c3fc0003891f82b4))


### Documentation

* add more examples ([139e807](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/139e8077775666aeeb935984de40d3d9d4044d32))

## 3.2.0 (2025-12-04)

Full Changelog: [v3.1.0...v3.2.0](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.1.0...v3.2.0)

### Features

* **api:** api update ([6526012](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/6526012dd2f88ad1e42daf6111cc45cea1c0f3af))
* **api:** api update ([f240a44](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/f240a447c1409192586e2dd19d37ff5e9e7ff18f))
* **api:** api update ([82355df](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/82355df0b06543f86991b8219152f59895e03a9c))
* **api:** api update ([c6bdab7](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/c6bdab747bce2549021cc03f0beaac490e539928))
* **api:** api update ([91e4095](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/91e40959b4c85f8d01205389c9b7410cc008b79f))
* **api:** api update ([4531c76](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/4531c76a0badbbee8c2fedf10a23871b9ad8fb10))


### Bug Fixes

* **client:** close streams without requiring full consumption ([c6dcaab](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/c6dcaab8858c9a20470d98d0c0d1523466d83570))
* compat with Python 3.14 ([a26a44c](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/a26a44c343765da9bd9f58dcf29a7af49738c605))
* **compat:** update signatures of `model_dump` and `model_dump_json` for Pydantic v1 ([1ef085f](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/1ef085f82040b406b8aa9501f2a6cafb5819c8fc))
* ensure streams are always closed ([0690ffd](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/0690ffd5784f3118199f4901a4272fd0e5a71dda))


### Chores

* **internal/tests:** avoid race condition with implicit client cleanup ([8181a06](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/8181a06f0f483e25e6db869e12294da5a6966a3a))
* **internal:** codegen related update ([45bc981](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/45bc98170b1ba23b6de8edba2e50d5f96b2ec40f))
* **internal:** grammar fix (it's -&gt; its) ([20dbdf5](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/20dbdf5377db585e380c061a2194a57fcbe28907))
* **package:** drop Python 3.8 support ([4115a5c](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/4115a5c863431d2c1af697c9e9a20f5d46f41d54))

## 3.1.0 (2025-10-22)

Full Changelog: [v3.0.1...v3.1.0](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.0.1...v3.1.0)

### Features

* **api:** api update ([f9b04a6](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/f9b04a6f32744afdfafa6bac6dc8e6cc514ad735))
* **api:** api update ([cac77ff](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/cac77ffde9e844dbaa0089e33d365fb6f01ad060))
* **api:** api update ([a5f4aa4](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/a5f4aa47ae06afd63a0a5f476023492e23b01d87))
* **api:** api update ([f8ea9b3](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/f8ea9b34e18900b9955ce810e396a9050a5a3683))
* **api:** api update ([a09c23c](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/a09c23c700f049b0b20a50bd7b09737981eebe4d))
* **api:** api update ([144ea2b](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/144ea2b7fb99d892088bc72a725fd8a0fecb0382))
* **api:** api update ([495bc26](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/495bc26f2f5aee49e6ac239011a1e9666f9c8e58))
* **api:** api update ([82bcadd](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/82bcaddd193d4ad155eb2651cb190a4a200800e1))
* **api:** api update ([da69d10](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/da69d104dc5f408a04d46c0266973fe404665cf8))
* **api:** api update ([75a179e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/75a179e93a759b83194806b4c561ad4035ae2714))
* **api:** api update ([56ec98d](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/56ec98d2485b1ebb16a832d4eac125d05a7a1993))
* **api:** manual updates ([7e16b74](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/7e16b749a22db9414de5faf17067f15cf37ff78a))
* **api:** manual updates ([4a1d8af](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/4a1d8af69e44413809219221e5a3ff3b102a7637))
* **api:** restore ScanReport ([5bba48d](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/5bba48def63831679f3f33475b9ed423c9726bbf))


### Bug Fixes

* **compat:** compat with `pydantic&lt;2.8.0` when using additional fields ([a055406](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/a055406b415d42d8b99284a200eaf0af694e14c3))


### Chores

* bump `httpx-aiohttp` version to 0.1.9 ([01ab00d](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/01ab00ddaf35da51b7c4a546c37f7d092357ffe4))
* **internal:** detect missing future annotations with ruff ([e087ecc](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e087ecc97867d858d138af0ebb7dfd7e919c14bb))

## 3.0.1 (2025-09-23)

Full Changelog: [v3.0.0...v3.0.1](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v3.0.0...v3.0.1)

### Features

* **api:** manual updates ([2be2f2c](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/2be2f2c124d8ac9b9d22c675c165be496c1793ba))

## 3.0.0 (2025-09-23)

Full Changelog: [v0.1.0-alpha.33...v3.0.0](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v0.1.0-alpha.33...v3.0.0)

### Chores

* update SDK settings ([d72d6b1](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/d72d6b163b84905c9772a97c73acf93a0b14e850))

## 0.1.0-alpha.33 (2025-09-23)

Full Changelog: [v0.1.0-alpha.32...v0.1.0-alpha.33](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/compare/v0.1.0-alpha.32...v0.1.0-alpha.33)

### Features

* **api:** add function for getting the JWT to help with auth ([2241969](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/22419698ee0da7065e42903753d033b0a6bce54c))
* **api:** api update ([79c778d](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/79c778d140f52ded1fcca54847619a3e66679b28))
* **api:** api update ([2820209](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/28202095eaebe32167155c5faa4de21ca55c8cf0))
* **api:** api update ([e3f1144](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e3f1144d0e00e094460d5f3c38cd696d8e2c16ab))
* **api:** api update ([0b76e66](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/0b76e66357ab10abb39f66a020117832dc506d16))
* **api:** api update ([545e9af](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/545e9af1c1cf3da2d8054d1721e3f2513b33f07c))
* **api:** api update ([4db1715](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/4db1715172e71f9b6a74794cea907359a7d96857))
* **api:** api update ([82c11fa](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/82c11fa6610e8f5dba2688767afb59fbfc61425d))
* **api:** api update ([beff32c](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/beff32cfc1c6007662c1e379c29aa8e83e87c840))
* **api:** api update ([f09759f](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/f09759f30636ee203b3fda40e35ce83f2aa0168d))
* **api:** api update ([021184c](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/021184c0ded6cb982542594a096e0998cbdb8fde))
* **api:** api update ([d84b79e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/d84b79ee8775415404386844eaace22ac17ad83d))
* **api:** api update ([367ecb5](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/367ecb595cb729696c90e04a1740ff42573510c9))
* **api:** api update ([92606a2](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/92606a2d8f3e242e40119ebd3234ae06d05dcbea))
* **api:** manual updates ([4e7ae89](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/4e7ae891898ecf0894200543406c69002d89dc74))
* **api:** manual updates ([1fbbe1e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/1fbbe1ed0bd99897a568f92ab1707140ff313753))
* **api:** manual updates ([09f3e8e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/09f3e8eee58ac5967af4d53cf6c6dc7e505fdea9))
* **api:** manual updates ([1744bae](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/1744bae7b54cc3362eed103f3351016f1e490946))
* **api:** manual updates ([4d57655](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/4d5765535a776f5e109457de67fd1306a6a93eed))
* **api:** manual updates ([61c01c3](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/61c01c3eec14a94987775265a3b8ba990b6b2d26))
* **api:** manual updates ([504fb70](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/504fb708ee7aa8f5b1d5f63632756035cec6ed70))
* **api:** manual updates ([b8b0a6a](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/b8b0a6a090d3a448af989a5518834a0d39f6cb7b))
* **api:** manual updates ([e520ec7](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e520ec71e6704a4f9776ec172f1f5a69b37de4b1))
* **api:** manual updates ([c831240](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/c831240cec0e47c320016af8dddf95cb38e8c59b))
* **api:** manual updates ([c578b41](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/c578b41dc6cb6829922068672672d344a90f784c))
* **api:** update python production repo ([439b1a8](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/439b1a838166994c6463738d0699f256453274f3))
* **api:** update security to override to Bearer ([0ee703c](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/0ee703c0bfde7ea23e99502c6a404664766a8d34))
* **api:** update via SDK Studio ([ed57dcd](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/ed57dcd64e8bb109d2eeb43860253019732aac5d))
* **api:** update via SDK Studio ([8863e61](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/8863e6140c0dbecc02951b0bebdd4d2410a780dc))


### Bug Fixes

* **package:** support direct resource imports ([8c35192](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/8c35192644c4921ae7ef1dd3f8b8ced673f41fcf))
* **parsing:** correctly handle nested discriminated unions ([e52f99d](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e52f99da532b2437aa5641a49aa17baa7c8f0e4a))
* **pydantic v1:** more robust ModelField.annotation check ([66ea37a](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/66ea37abf8cf30afb399dac27ab9b20ff9239e81))


### Chores

* **api:** remove unneeded files ([#50](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/issues/50)) ([e0e6e2b](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/e0e6e2bf8f87b82e30eb177b241a9c7913d49cce))
* broadly detect json family of content-type headers ([3df70db](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/3df70db5dc08bab75a9615ee5e5fa3ca985069d7))
* **ci:** add timeout thresholds for CI jobs ([9313327](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/93133273c8c86aacce264b38b319d8b21d2f0ad1))
* **ci:** fix installation instructions ([4127677](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/4127677b77a590fdb0fe10fffae8eb429a8cdc0b))
* **ci:** only use depot for staging repos ([758db79](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/758db7957c47763c859fa74d4a8fe6aa867113a8))
* **ci:** upload sdks to package manager ([b3c7382](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/b3c7382dbdb9a5f278b0bcf0e3409cf11fffe47a))
* configure new SDK language ([28b963b](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/28b963bd6a2c83b02d10d62414743271e83c7422))
* **internal:** avoid errors for isinstance checks on proxies ([3fb2e73](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/3fb2e73fae3388d8d6122ecc046ef64756c05864))
* **internal:** base client updates ([2c8e872](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/2c8e872ce0f712546d835cbb17db2f00851c7cb8))
* **internal:** bump pinned h11 dep ([f67609b](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/f67609b05c128b0e7f52ef85d31125d430ac4616))
* **internal:** bump pyright version ([4db92ef](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/4db92ef2f9773987c2abb473242d6acf0b887167))
* **internal:** codegen related update ([a10bc88](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/a10bc88d1542f573b58c81e616c48cc6da6c8a0e))
* **internal:** codegen related update ([d38c7bb](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/d38c7bb197c1f229fdbd31eb1dd86e20b98df6e1))
* **internal:** codegen related update ([f62836c](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/f62836cdbfc5871425b0f743349cc53bfb7aed14))
* **internal:** fix list file params ([7edb408](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/7edb4080770c52cb2aa450aa716f0099f48bd608))
* **internal:** import reformatting ([797c931](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/797c931eeea9b13e10d157d15e9075d18b4ff188))
* **internal:** minor formatting changes ([8a6ee86](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/8a6ee867788bd228bc6d3bcbe2694179c9075d84))
* **internal:** refactor retries to not use recursion ([b4a79b6](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/b4a79b6b82c3537a8d42593ff6f24166fcca217a))
* **internal:** update models test ([9b4b63e](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/9b4b63e95aed827cea45c88abc4b4314ac46274b))
* **package:** mark python 3.13 as supported ([ece5123](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/ece51230519f8299569d9d77b15b3a264d1fd1e1))
* **readme:** fix version rendering on pypi ([d2cf18b](https://github.com/hiddenlayerai/hiddenlayer-sdk-python/commit/d2cf18b0fd49629033a17b515f2a3adaa6ccab57))

## 0.1.0-alpha.32 (2025-09-19)

Full Changelog: [v0.1.0-alpha.31...v0.1.0-alpha.32](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.31...v0.1.0-alpha.32)

### Features

* **api:** api update ([a91887d](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/a91887d7f2d6022be03a9840684c8f16733fbff4))


### Chores

* do not install brew dependencies in ./scripts/bootstrap by default ([f84656f](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/f84656fbf20f36b2c9b68c393cd615fcb84649aa))

## 0.1.0-alpha.31 (2025-09-19)

Full Changelog: [v0.1.0-alpha.30...v0.1.0-alpha.31](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.30...v0.1.0-alpha.31)

### Features

* **api:** api update ([d782a16](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/d782a1623c60f12276d659b4ec2920cb019a464a))
* **api:** api update ([8a382c3](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/8a382c3b03866edd63304969f2c5ecf89ed70749))

## 0.1.0-alpha.30 (2025-09-18)

Full Changelog: [v0.1.0-alpha.29...v0.1.0-alpha.30](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.29...v0.1.0-alpha.30)

## 0.1.0-alpha.29 (2025-09-18)

Full Changelog: [v0.1.0-alpha.28...v0.1.0-alpha.29](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.28...v0.1.0-alpha.29)

### Features

* **api:** api update ([6472e4e](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/6472e4e38cdba10f8e6495bbd7c6da53c7165db0))


### Chores

* **types:** change optional parameter type from NotGiven to Omit ([724a3f5](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/724a3f51dfe3e25c73474f799fb0e07352eabbfe))

## 0.1.0-alpha.28 (2025-09-17)

Full Changelog: [v0.1.0-alpha.27...v0.1.0-alpha.28](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.27...v0.1.0-alpha.28)

### Chores

* **api:** remove unneeded files ([#50](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/issues/50)) ([e0e6e2b](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/e0e6e2bf8f87b82e30eb177b241a9c7913d49cce))

## 0.1.0-alpha.27 (2025-09-17)

Full Changelog: [v0.1.0-alpha.26...v0.1.0-alpha.27](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.26...v0.1.0-alpha.27)

### Features

* **api:** add Interactions endpoint ([dde9346](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/dde9346d35bbad61dbc108f14b982750e7031a96))
* **api:** add models for Interactions ([90e3bf1](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/90e3bf1a5235578723be8518829623f2609fb226))
* **api:** additional Interactions models ([8853eb3](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/8853eb317e31f642dfc3d8d98367131b5a743926))
* **api:** api update ([7e3f0ea](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/7e3f0ea87cc0ea5db73dc72051946cf5b00451c5))


### Bug Fixes

* **api:** drop Interactions Project model ([a4f3c6d](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/a4f3c6dacd62455ec6917c7d5ac21ae3fc928867))
* **api:** ensure correct HiddenLayer branding ([db14bba](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/db14bba1281cda6b8bd294f433eb1f400f8a8b76))
* **api:** properly namespace Interactions models ([ae8cbf7](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/ae8cbf798bed8dd7f7ee513dfc63c8f7aab7969f))
* **api:** remove all Interactions models ([8c049b0](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/8c049b0f5262d9b7ac805dd81ccd5bc0a13de37e))
* **api:** rename Interactions project model ([1a4a26c](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/1a4a26c4eee075b7cb7d194c52c59367c38822f0))
* **api:** set `default_env_prefix` to `HIDDENLAYER` in `client_settings` ([84a46a5](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/84a46a5dddc47e22c15b29b3bdd2a633066dfd43))
* **docs:** update docs url ([3314a6f](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/3314a6f7b7024c67dc866d9ed2c0a82feb74859c))


### Chores

* **internal:** update pydantic dependency ([a5b0e2e](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/a5b0e2eb759d7b327f4f415da6268081f488ddb5))

## 0.1.0-alpha.26 (2025-09-15)

Full Changelog: [v0.1.0-alpha.25...v0.1.0-alpha.26](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.25...v0.1.0-alpha.26)

### Features

* **api:** add sarif route ([337a430](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/337a4304e42008593296ef8084ea6b6f4453f709))

## 0.1.0-alpha.25 (2025-09-12)

Full Changelog: [v0.1.0-alpha.24...v0.1.0-alpha.25](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.24...v0.1.0-alpha.25)

### Features

* **api:** update tokenUrl ([cdc49d2](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/cdc49d29f21227398522bf7b388dcc573d27aebd))


### Chores

* **tests:** simplify `get_platform` test ([9f9d70c](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/9f9d70cc86012175becee389a438572560fef8e6))

## 0.1.0-alpha.24 (2025-09-11)

Full Changelog: [v0.1.0-alpha.23...v0.1.0-alpha.24](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.23...v0.1.0-alpha.24)

### Features

* improve future compat with pydantic v3 ([1aed84f](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/1aed84fc565e40734f229cf1ee2d86d7152f670a))


### Chores

* **internal:** move mypy configurations to `pyproject.toml` file ([ba5e158](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/ba5e1586993c00ec16aeb3195d4aae3ab8859bf7))

## 0.1.0-alpha.23 (2025-09-02)

Full Changelog: [v0.1.0-alpha.22...v0.1.0-alpha.23](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.22...v0.1.0-alpha.23)

### Features

* **api:** api update ([0192f46](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/0192f465bdabc8204a0889040502017c227cd4f3))
* **types:** replace List[str] with SequenceNotStr in params ([a5e1c2a](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/a5e1c2ac52a81996654d05931917fd0aec4ca7b6))

## 0.1.0-alpha.22 (2025-08-29)

Full Changelog: [v0.1.0-alpha.21...v0.1.0-alpha.22](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.21...v0.1.0-alpha.22)

### Features

* **api:** api update ([f523d38](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/f523d38d325d7289203b06c3d1e5243f654b283f))


### Chores

* **internal:** add Sequence related utils ([f0af51b](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/f0af51badaf337f14b0a64663f97f1d0a3b9976e))
* **internal:** update pyright exclude list ([6f11796](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/6f1179674007bbe5fd140204492223b4d35854f6))

## 0.1.0-alpha.21 (2025-08-26)

Full Changelog: [v0.1.0-alpha.20...v0.1.0-alpha.21](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.20...v0.1.0-alpha.21)

### Bug Fixes

* avoid newer type syntax ([2450326](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/2450326713c4b1363ce61096389623aed9a3fc5f))


### Chores

* **internal:** change ci workflow machines ([0184a6c](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/0184a6cc5a54c83c36a498d7cbcc32789db3b3be))
* **internal:** codegen related update ([2924314](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/29243141ec253dc932eafc66533f5e9e741cca99))
* **internal:** update comment in script ([1552b01](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/1552b0178410fc7b06edfaae412c41b282b3dcb5))
* update @stainless-api/prism-cli to v5.15.0 ([49e15d5](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/49e15d59663269cf65d53ed967dbca173707f1e8))
* update github action ([8aa456b](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/8aa456b76cc854b3419198adf8e544bab8bfaffe))

## 0.1.0-alpha.20 (2025-08-07)

Full Changelog: [v0.1.0-alpha.19...v0.1.0-alpha.20](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.19...v0.1.0-alpha.20)

### Features

* **api:** remove create /api/v2/models ([d2d1103](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/d2d110327ce164c9ace4747e0da49c162a12ffde))

## 0.1.0-alpha.19 (2025-08-06)

Full Changelog: [v0.1.0-alpha.18...v0.1.0-alpha.19](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.18...v0.1.0-alpha.19)

### Chores

* **internal:** fix ruff target version ([509ce89](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/509ce8922316e9136e4991a049dd4b22daaa9e88))

## 0.1.0-alpha.18 (2025-08-06)

Full Changelog: [v0.1.0-alpha.17...v0.1.0-alpha.18](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.17...v0.1.0-alpha.18)

## 0.1.0-alpha.17 (2025-08-06)

Full Changelog: [v0.1.0-alpha.16...v0.1.0-alpha.17](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.16...v0.1.0-alpha.17)

## 0.1.0-alpha.16 (2025-08-05)

Full Changelog: [v0.1.0-alpha.15...v0.1.0-alpha.16](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.15...v0.1.0-alpha.16)

## 0.1.0-alpha.15 (2025-08-04)

Full Changelog: [v0.1.0-alpha.14...v0.1.0-alpha.15](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.14...v0.1.0-alpha.15)

## 0.1.0-alpha.14 (2025-07-31)

Full Changelog: [v0.1.0-alpha.13...v0.1.0-alpha.14](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.13...v0.1.0-alpha.14)

## 0.1.0-alpha.13 (2025-07-31)

Full Changelog: [v0.1.0-alpha.12...v0.1.0-alpha.13](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.12...v0.1.0-alpha.13)

### Features

* **api:** api update ([ab856d6](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/ab856d679d1886feb580ae99b79790ab511a125c))
* **api:** manual updates ([f926e12](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/f926e12f4ed77fa2777c354944e03f28c98fd989))
* **api:** remove model intel routes ([dff1d61](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/dff1d610507c2ecbac95b4c195d78d7494f68c3f))
* **client:** support file upload requests ([c00c3a0](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/c00c3a0f8bc1ab385d6f7e7895cf1033cc5d3dcc))


### Chores

* remove custom code ([aa328cc](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/aa328ccd2f408272249035c3fdbc5728e5e1cd49))

## 0.1.0-alpha.12 (2025-07-25)

Full Changelog: [v0.1.0-alpha.11...v0.1.0-alpha.12](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.11...v0.1.0-alpha.12)

### Features

* **api:** manual updates ([03fdded](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/03fddedb61bda77435ade41ffdc7286295dac2f1))


### Chores

* **project:** add settings file for vscode ([d6407aa](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/d6407aae7256cb72bdb447f3e6fd20ee36d12119))

## 0.1.0-alpha.11 (2025-07-23)

Full Changelog: [v0.1.0-alpha.10...v0.1.0-alpha.11](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.10...v0.1.0-alpha.11)

### Features

* **api:** manual updates ([83758c8](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/83758c8f08d6cf44413d8703da5c170e29751a6a))

## 0.1.0-alpha.10 (2025-07-23)

Full Changelog: [v0.1.0-alpha.9...v0.1.0-alpha.10](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.9...v0.1.0-alpha.10)

### Bug Fixes

* **parsing:** parse extra field types ([c62653d](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/c62653dcbd61315c94430b5cc155051e4c0f6cbb))

## 0.1.0-alpha.9 (2025-07-22)

Full Changelog: [v0.1.0-alpha.8...v0.1.0-alpha.9](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.8...v0.1.0-alpha.9)

### Features

* **api:** api update ([e86ec2d](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/e86ec2d17d3918f698fea2e7b809ad3ca9d47c0b))

## 0.1.0-alpha.8 (2025-07-22)

Full Changelog: [v0.1.0-alpha.7...v0.1.0-alpha.8](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.7...v0.1.0-alpha.8)

### Features

* **api:** api update ([5e105bc](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/5e105bc648ffd9e084494d327ee7399ad5079f43))

## 0.1.0-alpha.7 (2025-07-22)

Full Changelog: [v0.1.0-alpha.6...v0.1.0-alpha.7](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.6...v0.1.0-alpha.7)

### Features

* **api:** api update ([2433e73](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/2433e73b7c551f02db091efb9af210632f0032cd))


### Bug Fixes

* **parsing:** ignore empty metadata ([f3b496b](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/f3b496b5f48e4bd6aa38ab260c76cface06bea8a))


### Chores

* **types:** rebuild Pydantic models after all types are defined ([186ccda](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/186ccda280184623ff694cdbce1eae5c98e57aa9))

## 0.1.0-alpha.6 (2025-07-18)

Full Changelog: [v0.1.0-alpha.5...v0.1.0-alpha.6](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.5...v0.1.0-alpha.6)

### Features

* **api:** added PUT /api/v2/models to config ([d2be4c9](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/d2be4c99d166db198c902efe6e9430b7ded0d270))

## 0.1.0-alpha.5 (2025-07-17)

Full Changelog: [v0.1.0-alpha.4...v0.1.0-alpha.5](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.4...v0.1.0-alpha.5)

### Features

* **api:** api update ([5aee97f](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/5aee97f2d8baa684f1b83c9db4df274fc2ce3548))

## 0.1.0-alpha.4 (2025-07-17)

Full Changelog: [v0.1.0-alpha.3...v0.1.0-alpha.4](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.3...v0.1.0-alpha.4)

### Features

* **api:** added sensor update ([6a77a18](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/6a77a187141a0775d7a50c268205ce1be99e82fc))

## 0.1.0-alpha.3 (2025-07-16)

Full Changelog: [v0.1.0-alpha.2...v0.1.0-alpha.3](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.2...v0.1.0-alpha.3)

## 0.1.0-alpha.2 (2025-07-16)

Full Changelog: [v0.1.0-alpha.1...v0.1.0-alpha.2](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.1.0-alpha.1...v0.1.0-alpha.2)

## 0.1.0-alpha.1 (2025-07-15)

Full Changelog: [v0.0.1-alpha.0...v0.1.0-alpha.1](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/compare/v0.0.1-alpha.0...v0.1.0-alpha.1)

### Features

* **api:** add function for getting the JWT to help with auth ([2241969](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/22419698ee0da7065e42903753d033b0a6bce54c))
* **api:** added offset-page pagination scheme ([6e98ef8](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/6e98ef832b83450ad4fed47c1e4a23fb9bfb0922))
* **api:** api update ([7a4683b](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/7a4683b104d18b815a829cdb0e8d01ca56280262))
* **api:** api update ([0b76e66](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/0b76e66357ab10abb39f66a020117832dc506d16))
* **api:** api update ([545e9af](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/545e9af1c1cf3da2d8054d1721e3f2513b33f07c))
* **api:** api update ([4db1715](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/4db1715172e71f9b6a74794cea907359a7d96857))
* **api:** api update ([82c11fa](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/82c11fa6610e8f5dba2688767afb59fbfc61425d))
* **api:** api update ([beff32c](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/beff32cfc1c6007662c1e379c29aa8e83e87c840))
* **api:** api update ([f09759f](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/f09759f30636ee203b3fda40e35ce83f2aa0168d))
* **api:** api update ([021184c](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/021184c0ded6cb982542594a096e0998cbdb8fde))
* **api:** api update ([d84b79e](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/d84b79ee8775415404386844eaace22ac17ad83d))
* **api:** api update ([367ecb5](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/367ecb595cb729696c90e04a1740ff42573510c9))
* **api:** api update ([92606a2](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/92606a2d8f3e242e40119ebd3234ae06d05dcbea))
* **api:** manual updates ([7e068b5](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/7e068b527b5ec5de48660db3dc7834b0dbd19944))
* **api:** manual updates ([09f3e8e](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/09f3e8eee58ac5967af4d53cf6c6dc7e505fdea9))
* **api:** manual updates ([1744bae](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/1744bae7b54cc3362eed103f3351016f1e490946))
* **api:** manual updates ([4d57655](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/4d5765535a776f5e109457de67fd1306a6a93eed))
* **api:** manual updates ([61c01c3](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/61c01c3eec14a94987775265a3b8ba990b6b2d26))
* **api:** manual updates ([504fb70](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/504fb708ee7aa8f5b1d5f63632756035cec6ed70))
* **api:** manual updates ([b8b0a6a](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/b8b0a6a090d3a448af989a5518834a0d39f6cb7b))
* **api:** manual updates ([e520ec7](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/e520ec71e6704a4f9776ec172f1f5a69b37de4b1))
* **api:** manual updates ([c831240](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/c831240cec0e47c320016af8dddf95cb38e8c59b))
* **api:** manual updates ([c578b41](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/c578b41dc6cb6829922068672672d344a90f784c))
* **api:** update security to override to Bearer ([0ee703c](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/0ee703c0bfde7ea23e99502c6a404664766a8d34))
* **api:** update via SDK Studio ([ed57dcd](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/ed57dcd64e8bb109d2eeb43860253019732aac5d))
* **api:** update via SDK Studio ([8863e61](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/8863e6140c0dbecc02951b0bebdd4d2410a780dc))


### Bug Fixes

* **client:** don't send Content-Type header on GET requests ([7e4a8b8](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/7e4a8b8200d9c0caeb2bd94ffc24167a62aa0ff5))
* **package:** support direct resource imports ([8c35192](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/8c35192644c4921ae7ef1dd3f8b8ced673f41fcf))
* **parsing:** correctly handle nested discriminated unions ([e52f99d](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/e52f99da532b2437aa5641a49aa17baa7c8f0e4a))
* **pydantic v1:** more robust ModelField.annotation check ([66ea37a](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/66ea37abf8cf30afb399dac27ab9b20ff9239e81))


### Chores

* broadly detect json family of content-type headers ([3df70db](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/3df70db5dc08bab75a9615ee5e5fa3ca985069d7))
* **ci:** add timeout thresholds for CI jobs ([9313327](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/93133273c8c86aacce264b38b319d8b21d2f0ad1))
* **ci:** fix installation instructions ([4127677](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/4127677b77a590fdb0fe10fffae8eb429a8cdc0b))
* **ci:** only use depot for staging repos ([758db79](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/758db7957c47763c859fa74d4a8fe6aa867113a8))
* **ci:** upload sdks to package manager ([b3c7382](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/b3c7382dbdb9a5f278b0bcf0e3409cf11fffe47a))
* configure new SDK language ([28b963b](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/28b963bd6a2c83b02d10d62414743271e83c7422))
* **internal:** avoid errors for isinstance checks on proxies ([3fb2e73](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/3fb2e73fae3388d8d6122ecc046ef64756c05864))
* **internal:** base client updates ([2c8e872](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/2c8e872ce0f712546d835cbb17db2f00851c7cb8))
* **internal:** bump pinned h11 dep ([f67609b](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/f67609b05c128b0e7f52ef85d31125d430ac4616))
* **internal:** bump pyright version ([4db92ef](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/4db92ef2f9773987c2abb473242d6acf0b887167))
* **internal:** codegen related update ([a10bc88](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/a10bc88d1542f573b58c81e616c48cc6da6c8a0e))
* **internal:** codegen related update ([d38c7bb](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/d38c7bb197c1f229fdbd31eb1dd86e20b98df6e1))
* **internal:** codegen related update ([f62836c](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/f62836cdbfc5871425b0f743349cc53bfb7aed14))
* **internal:** fix list file params ([7edb408](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/7edb4080770c52cb2aa450aa716f0099f48bd608))
* **internal:** import reformatting ([797c931](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/797c931eeea9b13e10d157d15e9075d18b4ff188))
* **internal:** minor formatting changes ([8a6ee86](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/8a6ee867788bd228bc6d3bcbe2694179c9075d84))
* **internal:** refactor retries to not use recursion ([b4a79b6](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/b4a79b6b82c3537a8d42593ff6f24166fcca217a))
* **internal:** update models test ([9b4b63e](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/9b4b63e95aed827cea45c88abc4b4314ac46274b))
* **package:** mark python 3.13 as supported ([ece5123](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/ece51230519f8299569d9d77b15b3a264d1fd1e1))
* **readme:** fix version rendering on pypi ([d2cf18b](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/d2cf18b0fd49629033a17b515f2a3adaa6ccab57))
* update SDK settings ([345840c](https://github.com/hiddenlayer-engineering/hiddenlayer-sdk-python/commit/345840cfaec887645d112636bde1b1a88374a4b6))
