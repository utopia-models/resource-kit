# Fork the resource kit and point Eagle Eye and Eagle Live at it

The kit is free (Apache-2.0). Fork it, add the people, playbooks and message templates your business copies, and point your
self-hosted Eagle Eye and Eagle Live at your fork. Agent Eagle ships inside Eagle Live, so pointing Eagle Live at the kit covers it too.

**Have us run it: $200/mo** at [utopiamodels.ai/eagle](https://utopiamodels.ai/eagle). We set up Eagle Eye, Eagle Live and your own
kit, you get one call a week with us, and support Mon-Fri 9-5 ET.

## 1. Get your own copy

**With a GitHub account (recommended: you can pull our updates later)**

1. Open [github.com/utopia-models/resource-kit](https://github.com/utopia-models/resource-kit) and press **Fork**. Make it private if your
   entries name clients.
2. Clone your fork onto the machine that runs Eagle Eye and Eagle Live:
   ```bash
   git clone https://github.com/<you>/resource-kit ~/resource-kit
   ```
3. To take our new entries later: `cd ~/resource-kit && git remote add upstream https://github.com/utopia-models/resource-kit && git pull upstream main`.

**Without GitHub**

```bash
git clone https://github.com/utopia-models/resource-kit ~/resource-kit     # or download the ZIP from the repo page and unzip it there
```

Edit it in place. `git pull` still brings our updates; commit your own edits first so they merge.

## 2. Add your own entries

Everything lives in `map.yaml`; the field list is under **Format** in the [README](README.md). Add an entry under `entries:`:

```yaml
- id: acme-follow-up-after-demo        # unique, kebab-case; this is what Eagle Eye shows and cites
  domain: client_relations             # one of `domains` at the top of map.yaml
  feeds: [roosts]                      # hunts | universe | funnel | roosts | finance | life | platform
  target: "Follow-up after a demo call (our own template)"
  kind: doc
  status: chosen
  evidence: read
  pointers:
    docs: https://example.com/your-public-source      # a URL that answers HTTP 200; point at it, never paste a copy
  what_we_copy: "Send within 24 h, one line on what they said, one next step with a date."
  how: copy
```

- **Which message an account's next step copies:** the `copy_kinds:` block near the top of `map.yaml` maps each client message kind
  (`follow_up`, `scheduling`, `proposal`, `account_check_in`, ...) to an entry id. Point a kind at your own entry to make Eagle Eye cite it.
- **Interview and call prep for Eagle Live:** entries with `domain: interview_prep` are what Eagle Live reads. Copy the shape of
  `interview-recruiter-screen` in `map.yaml` (`what_we_copy` becomes the rules; `pointers.docs` the sources; optional `qtypes`,
  `structure`, `slots`, `examples`).
- **Check before you use it:** `python3 scripts/check-map.py` (ids, domains, mapping) and, if the fork is public,
  `bash scripts/pii-grep.sh`. Look things up with `python3 tools/kit lookup "follow up"` (needs PyYAML).

## 3. Point Eagle Eye at it

Eagle Eye's server reads the kit's `map.yaml` from the file named by `FLEET_RESOURCE_KIT` (default `/srv/resource-kit/map.yaml`).
The self-host module (`eagle-eye/self-host/`) already mounts a folder at `/kit` and sets `FLEET_RESOURCE_KIT=/kit/map.yaml`;
name your checkout in `self-host/.env` and restart:

```bash
EAGLE_KIT_DIR=/home/you/resource-kit     # an absolute path to your clone
docker compose up -d
```

Running the server without Docker: `FLEET_RESOURCE_KIT=~/resource-kit/map.yaml npm start` in `eagle/server`. Restart after an edit
to `copy_kinds`; with no kit found the server logs `resource kit map.yaml not found` and account rows carry no copy entry.

## 4. Point Eagle Live (and Agent Eagle) at it

Eagle Live reads the kit in this order, first hit wins:

| env | what it reads |
|---|---|
| `EAGLE_LIVE_KIT_JSON` | a JSON export: `{"entries": [...]}` or a list of entries |
| `EAGLE_LIVE_KIT_MAP` | your `map.yaml`; every `domain: interview_prep` entry (needs PyYAML) |
| (neither set) | the snapshot bundled in Eagle Live, `server/prepgen/kit.json`, so a fresh install works offline |

So in Eagle Live's env file (`self-host/.env`, or `eagle-live.env` for a plain install):

```bash
EAGLE_LIVE_KIT_DIR=/home/you/resource-kit   # the self-host module mounts it read-only at /kit
EAGLE_LIVE_KIT_MAP=/kit/map.yaml            # without Docker: ~/resource-kit/map.yaml
```

To bake your entries into Eagle Live's offline snapshot instead, run from an Eagle Live checkout:
`python3 scripts/kit-sync.py ~/resource-kit`.

## License

Your fork keeps the [Apache License 2.0](LICENSE) and the [NOTICE](NOTICE). Packs that carry their own license (for example MIT)
keep it. Made by [Utopia Models, Inc.](https://utopiamodels.ai)
