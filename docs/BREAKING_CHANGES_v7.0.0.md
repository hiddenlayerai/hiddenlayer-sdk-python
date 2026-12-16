# Breaking API Changes: v6.x → v7.0.0

v7.0.0 is generated from an API specification that changes the types of Runtime Security evaluations, triage, compliance projects, rulesets, ruleset settings and policy packs. The clients, their options, the model and community scanners and every other method stay as in v6.0.0. Most code meets only the first change: two types in the result of `runtime.evaluate_interaction` are renamed, with the same values, so comparisons such as `outcome.action == "BLOCK"` keep working and only imports and annotations change. `BLOCK` handling changes too: see [Runtime evaluation](#runtime-evaluation). The other changes affect code that manages projects, rulesets or policy packs.

## Contents

1. [Runtime evaluation](#runtime-evaluation)
2. [Triage (beta)](#triage-beta)
3. [Compliance projects](#compliance-projects)
4. [Rulesets](#rulesets)
5. [Ruleset settings](#ruleset-settings)
6. [Policy packs](#policy-packs)
7. [Deprecated methods](#deprecated-methods)
8. [Other changes](#other-changes)
9. [New APIs](#new-apis)
10. [Migration checklist](#migration-checklist)

## Runtime evaluation

In the `InteractionEvaluationResponse` that `runtime.evaluate_interaction` returns, two fields have new types:

| Field | v6.x | v7.0.0 | Values |
|---|---|---|---|
| `outcome.action` | `InteractionEvaluationOutcomeAction` | `RuntimeAction` | `NONE`, `DETECT`, `REDACT`, `BLOCK` in both |
| `outcome.detections[].risk_level` | `TriageSeverity` | `ThreatLevel` | `LOW`, `MEDIUM`, `HIGH`, `CRITICAL` in both |

`InteractionEvaluationOutcomeAction` and `TriageSeverity` are removed, so importing either raises `ImportError` at run time. Type checkers don't report it: `hiddenlayer` resolves its names lazily, through a module `__getattr__`, so they type an unknown name as `Any`. Search the code for the old names. Both pairs are string literal types, so the values are the same `str`s and comparisons with strings are unchanged:

```python
# v6.x
from hiddenlayer import InteractionEvaluationOutcomeAction, TriageSeverity


def must_stop(action: InteractionEvaluationOutcomeAction, risk_levels: list[TriageSeverity]) -> bool:
    return action == "BLOCK" or "CRITICAL" in risk_levels


# v7.0.0
from hiddenlayer import RuntimeAction, ThreatLevel


def must_stop(action: RuntimeAction, risk_levels: list[ThreatLevel]) -> bool:
    return action == "BLOCK" or "CRITICAL" in risk_levels


# v6.x and v7.0.0
result = client.runtime.evaluate_interaction(metadata=metadata, interaction=interaction)
if must_stop(result.outcome.action, [detection.risk_level for detection in result.outcome.detections]):
    raise PermissionError("Blocked by policy")
```

The v7.0.0 API documentation describes `BLOCK` differently from v6.x: `outcome.effective_interaction` is the interaction unchanged, not a replacement response, so stop the interaction instead of forwarding it.

`metadata.project` adds `policy_pack_id`, the policy pack the evaluation applied. Its `policy_id` and `configuration_id` are deprecated in favour of it. `policy_pack_id` is required, so against an API that doesn't return it yet, such as an older self-hosted deployment, `runtime.evaluate_interaction` raises `hiddenlayer.core.ParsingError`.

## Triage (beta)

`TriageSeverity` is removed, and `ThreatLevel`, with the same four values, takes its place: on `TriageIssue.severity`, on `TriageSeverityCount.severity` in `triage.reports.list`, and on the `severity` filter of `triage.issues.list`. `triage.issues.update` is unchanged: `TriageIssuePatchSeverity.severity` stays untyped. Only code that names the type changes:

```python
# v6.x
from hiddenlayer import TriageSeverity

severities: list[TriageSeverity] = ["CRITICAL", "HIGH"]
for issue in client.triage.issues.list(severity=severities):
    print(issue.severity)

# v7.0.0
from hiddenlayer import ThreatLevel

severities: list[ThreatLevel] = ["CRITICAL", "HIGH"]
for issue in client.triage.issues.list(severity=severities):
    print(issue.severity)
```

## Compliance projects

| | v6.x | v7.0.0 |
|---|---|---|
| `compliance.projects.list` | takes `q` | no `q`; filter with `name` or the new `alias`, or search with the new `compliance.project_searches.create`, which takes `q` |
| `compliance.projects.create`, `update` | take `tags` and `assets` | neither; `is_default=True` makes the project the tenant's default |
| `compliance.projects.get` | returns `compliance.GetProjectsResponse` | returns `GetProjectItem`, the type of `list`'s items |
| `compliance.projects.delete` | returns `None` | returns a `Dict[str, Any]` |
| `GetProjectItem.project_alias` | `Optional[str]` | `str`, empty when the project has no alias |
| `GetProjectItem.escalation_details` | `Optional[ProjectDetailsEscalationDetails]` | `ProjectDetailsEscalationDetails` |
| `GetProjectItem.is_default` | only on `GetProjectsResponse` | `bool`, so `list`'s items have it too |
| `GetProjectItem.tags`, `assets` | `Optional` | removed; system-assigned metadata is in `system_annotations` |
| `risk_level` of `GetProjectItem`, `create` and `update` | `ProjectDetailsRiskLevel` | `ProjectRiskLevel`; the values are `low`, `medium` and `high` in both |

These types are removed: `hiddenlayer.compliance.GetProjectsResponse`, `AssetId`, `IsDefaultProject`, `ProjectDetailsRiskLevel`, `ProjectDetailsRiskLevelZero`, and `PreconditionFailedErrorBody`, which no method used. As in [Runtime evaluation](#runtime-evaluation), importing one fails only at run time.

```python
# v6.x
project = client.compliance.projects.get(project_id)
print(project.name, project.tags)
if project.project_alias is None:
    print("No alias")

# v7.0.0
project = client.compliance.projects.get(project_id)
print(project.name, project.system_annotations)
if not project.project_alias:
    print("No alias")
```

## Rulesets

`compliance.rule_sets.create` and `update` take only the fields a client sets, those of the new `RuleSetRequest`: `name`, an optional `description`, `tags`, and the new `establish_as_baseline`. They no longer take `created_at`, `created_by`, `modified_at`, `modified_by`, `is_editable` or `is_established`, which the API sets. `description` was required in v6.x.

| Method | v6.x returns | v7.0.0 returns |
|---|---|---|
| `compliance.rule_sets.create` | `GetRuleSetItem` | `RuleSetId`, whose `rule_set_id` is the new ruleset's ID |
| `compliance.rule_sets.update` | `None` | `RuleSetId` |
| `compliance.rule_sets.delete` | `None` | a `Dict[str, Any]` |

`compliance.rule_sets.list` no longer takes `q`. On the `GetRuleSetItem` that `get` and `list` return, `tags` is a `Dict[str, str]` and `settings` a list, where both were `Optional`.

```python
# v6.x
rule_set = client.compliance.rule_sets.create(name="Strict", description="Blocks prompt injection")
print(rule_set.rule_set_id, rule_set.modified_at)

# v7.0.0
created = client.compliance.rule_sets.create(name="Strict", description="Blocks prompt injection")
if created.rule_set_id is not None:
    rule_set = client.compliance.rule_sets.get(created.rule_set_id)
    print(rule_set.rule_set_id, rule_set.modified_at)
```

## Ruleset settings

`compliance.rule_sets.settings.update` takes `if_unmodified_since`, sent as `If-Unmodified-Since`, in place of `if_match` (`If-Match`), as `compliance.rule_sets.update` and `compliance.projects.update` already did.

```python
# v6.x
client.compliance.rule_sets.settings.update(rule_set_id, "aidr-genai", settings=settings, if_match=etag)

# v7.0.0
client.compliance.rule_sets.settings.update(
    rule_set_id, "aidr-genai", settings=settings, if_unmodified_since="Tue, 15 Dec 2026 10:00:00 GMT"
)
```

| Method | v6.x returns | v7.0.0 returns |
|---|---|---|
| `compliance.rule_sets.settings.create` | `SettingsId` | `UpsertRuleSetSettingsResult`, with `rule_set_id` and `settings_id` |
| `compliance.rule_sets.settings.update` | `None` | `UpsertRuleSetSettingsResult` |
| `compliance.rule_sets.settings.delete` | `None` | a `Dict[str, Any]` |

The `overlay` argument of `settings.list` and `settings.get` is typed `SettingsOverlay`, `"defaults"` or `"constraints"`, where it was `str`. `settings.get` also takes `if_none_match`.

## Policy packs

`PolicyPack.settings`, returned by `governance.policy_packs.create`, `get` and `update`, is a list of `SettingsDetails` where it was a list of `SettingsDetailsWithSchema`, so its items have no `json_schema`. `compliance.rule_sets.settings.get` and `list` still return the schema when passed an `overlay`.

The policy pack methods (`governance.policy_packs.list`, `create`, `recommendations`, `get`, `update` and `delete`) and `governance.rule_packs.list` are no longer beta, and no longer emit a `BetaWarning`.

## Deprecated methods

The API deprecates `interactions.analyze` (`POST /detection/v1/interactions`) and `prompt_analyzer.create` (`POST /api/v1/submit/prompt-analyzer`). In v7.0.0 neither emits a warning or says so in its docstring, and both work as in v6.x. For new code, `runtime.evaluate_interaction` evaluates a whole interaction, tool calls included, and `detection.interactions.create`, new in v7.0.0, takes the `metadata`, `input`, `output` and `hl_project_id` of `interactions.analyze`, in the v2 message format, and sends them to `POST /detection/v2/interactions`.

## Other changes

- `scans.upload.start` no longer requires `model_name` or `model_version`.
- A 413 from the `evaluations.red_team_v2` methods (beta) raises `ContentTooLargeError` with the decoded JSON body, usually a `dict`, where v6.x parsed it as a `ProblemDetailsV2`.
- `SsoIntegrationSamlV2`, which `sso_integrations.create`, `get` and `update` return, has a new required `request_signing`, an `SsoIntegrationRequestSigning`. Code that builds one, as in a test, must pass it, and against an API that doesn't return it yet, those methods raise `hiddenlayer.core.ParsingError`.
- A 503 from `runtime.evaluate_interaction` raises `ServiceUnavailableError`, a subclass of `ApiError`, where v6.x raised `ApiError`.
- Some compliance methods raise a different error class, so an `except` for the v6.x class no longer catches the error:
  - `compliance.rule_sets.settings.update` answers an `if_unmodified_since` that isn't the settings' last modification time with a 409, which raises `ConflictError`. v6.x documented a 412 and raised `PreconditionFailedError`.
  - A 422 from `compliance.rule_sets.create` raises `ApiError`, not `UnprocessableEntityError`.
  - `compliance.rule_sets.delete` raises `ConflictError` for a 409, when a project uses the ruleset, and no longer raises `NotFoundError`: the v7.0.0 documentation says a ruleset ID that doesn't exist returns 200.

## New APIs

v7.0.0 adds `client.detection` (the v2 interactions endpoint, interaction and session searches, sessions and saved queries), `client.reporting.runtime_security`, `compliance.project_searches.create` and `governance.detection_rules`. [reference.md](../reference.md) lists each method.

## Migration checklist

- [ ] Replace `InteractionEvaluationOutcomeAction` with `RuntimeAction`, `TriageSeverity` with `ThreatLevel`, and `ProjectDetailsRiskLevel` with `ProjectRiskLevel`, in imports and annotations, and remove imports of the other types that [Compliance projects](#compliance-projects) lists as removed.
- [ ] Stop forwarding `outcome.effective_interaction` when `outcome.action` is `BLOCK`.
- [ ] Remove `q` from `compliance.projects.list` and `compliance.rule_sets.list`; search projects with `compliance.project_searches.create`.
- [ ] Remove `tags` and `assets` from `compliance.projects.create` and `update`, and read `system_annotations` where a project's `tags` were read.
- [ ] Read `compliance.projects.get` as a `GetProjectItem`, and treat an empty `project_alias` as no alias.
- [ ] Pass only `name`, `description`, `tags` and `establish_as_baseline` to `compliance.rule_sets.create` and `update`, and read the new ruleset with `get`.
- [ ] Pass `if_unmodified_since` instead of `if_match` to `compliance.rule_sets.settings.update`, and catch `ConflictError` there instead of `PreconditionFailedError`.
- [ ] Catch `ConflictError` instead of `NotFoundError` from `compliance.rule_sets.delete`, and a 422 from `compliance.rule_sets.create` as an `ApiError`.
- [ ] Read settings schemas from `compliance.rule_sets.settings.list` or `get` with an `overlay`, not from `PolicyPack.settings`.
- [ ] Write new code with `runtime.evaluate_interaction` or `detection.interactions.create`, not `interactions.analyze` or `prompt_analyzer.create`.
