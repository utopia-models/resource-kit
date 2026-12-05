# Copy map (resource kit): structure and architecture (ask 5307; moved to its own repository 2026-11-30)

"Copy map" and "resource kit" are one thing: `map.yaml` at the root of this repository. Format is in `README.md`.

## Parts
| Part | Path | Role |
|---|---|---|
| Data | `map.yaml` | Flat `entries` list (id, domain, target, kind, ring, pointers, copy, how, owner, last_checked) plus `domains`, `how_labels`, `copy_kinds`, `owned`. Single source of truth. |
| Research notes | `research-*.yaml` | Evidence behind entries; cited by `refs`. Not read by code. |
| Owned material | `sources/fazio/`, `sources/fazio-notes/`, `fazio-applied/` | Material we hold that entries point at; attached by `kit lookup` through the `owned:` block and entry `local:` / `modules:` fields (paths relative to the repository root). |
| Readers (fleet repository) | `control/filing/copymap.py`, `control/filing/kit`, `control/filing/kit_hook.py`, `eagle/kit/kit.py`, `eagle/server/src/roosts.ts`, `control/contacts/agent.py` | Find the map at `$FLEET_RESOURCE_KIT`, else `/srv/resource-kit/map.yaml`. A missing map is an error, never "no prior art". |
| Checkout | gitops component `resource-kit` (`lib/_infra/gitops/components.json` in the fleet repository) | Keeps `/srv/resource-kit` at this repository's main on both servers. Read-only: never edit it on the box. |
| Pointer check | `tools/copy_map/check_pointers.py` | Every pointer URL must answer HTTP 200 (public repositories are fetched without a token). |
| Weekly refresh | `tools/copy_map/refresh.py` + the fleet's `fleet-copy-map-refresh.{service,timer}` | Mon timer clones this repository, edits `map.yaml`, opens one pull request here. |
| Re-apply | the fleet's `control/fazio_reapply/` | Hourly: files one task when `sources/fazio/notes/course/*/*/transcript.md` holds lessons the `fazio-applied/` rules have not read. |

## Flow
Tyler/Architect/job open a pull request against this repository -> the fleet's checkout pulls main -> filing reads `map.yaml` at plan start and validation -> a plan cites an entry id -> the weekly job checks pointers and proposes edits in one pull request.
