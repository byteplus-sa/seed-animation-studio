---
name: seed3d
description: Generate 3D assets with BytePlus Seed3D using curl. Use for Seed 3D image-to-3D requests, task checks, or API setup. Not for Seedance video, Hyper3D, or Hitem3d generation.
---

# Seed 3D

Use `scripts/seed3d.sh` for the pinned single-image Seed3D request.
Read [the API reference](references/api.md) before changing the request or
interpreting advanced capabilities. This skill is self-contained and does not
require another skill.

## Boundaries

- **Model:** `dola-seed3d-3-0-261128`. Preserve this pin; ask before changing it.
- **Endpoint:** `https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations/tasks`.
- **Default request:** one `front_view` reference, textured, medium geometry,
  4K texture, GLB output. These are the supplied example's explicit settings,
  not a claim about server defaults.
- **Access:** Seed3D 3.0 requires approved ModelArk API access and active billing.
  Having an API key does not prove model access.
- **Evidence limit:** submission follows the supplied curl example. The `get`
  helper uses the shared ModelArk task URL documented for another 3D model;
  its compatibility and response shape have not been live-verified for Seed3D.
  Do not treat that model's artifact fields or expiration period as Seed3D facts.
- **No implicit spending:** a setup, documentation, or dry-run request is not
  authorization to generate. Before submitting, state the image, settings,
  and estimated charge and obtain approval unless already explicitly approved.
  The supplied overview lists about **USD 0.504** for medium geometry plus
  4K texture, before account-specific terms; this is not a live price quote.

## Setup

Run from the project root using Bash, curl **7.76+**, and jq **1.6+**.
Python 3 is required only for the offline tests.

1. Have the user place `ARK_API_KEY` in the project-root `.env`, following
   `.env.example`. Leave an existing `.env` untouched. Suggest file mode `600`.
2. Do not ask the user to paste their key into chat. Never print `.env`, use
   `source`/`eval`, add credentials to arguments, or run with shell tracing.
3. Use the script's automatic loading. Exported `ARK_API_KEY` takes precedence,
   including an explicitly empty value. If it is unset, `SEED3D_ENV_FILE`
   selects a dotenv file; otherwise the helper uses the project-root `.env`,
   independently of the working directory.
4. Accept unquoted, single-quoted, or double-quoted literal values and optional
   `export`. Do not use inline comments, interpolation, multiline values,
   duplicate key assignments, or command substitution in the key assignment.
   Other variables are ignored; dotenv content is never executed.

## Prepare the Image

Ask for an image URL if none was supplied. Use a clear reference showing one
object with an unobstructed silhouette. The URL must be an HTTPS resource the
service can access without browser cookies; a local file path or a Lark sharing
page is not an image URL. Do not upload private images without authorization.

The helper performs syntax validation, not DNS, accessibility, image-format,
or dimension checks. It does not fetch the image itself. Confirm that a URL is
publicly reachable or intentionally presigned, with enough lifetime for queue
and generation time. Never put an API key in an image URL.

## Preview and Submit

Preview the exact supplied example without credentials or network access:

```bash
bash .agents/skills/seed3d/scripts/seed3d.sh submit \
  'https://arkdocs-en.tos-ap-southeast-1.volces.com/images/seed3d-3-0/seed3d-textured-reference' \
  --dry-run
```

For an approved generation, replace the image URL as needed and remove
`--dry-run`. Do not default to the example image when the user means their own
asset. Successful calls print the full JSON object; errors exit nonzero.

Record the returned task ID immediately, together with the model, image
provenance, settings, and response. Keep task records and generated assets in
the selected ignored `projects/<production>/seed3d-output/` directory using
unique names. Do not overwrite
earlier results. Avoid putting signed URLs in shared documents.

## Retrieve a Task

Run a single read with the actual returned task ID:

```bash
bash .agents/skills/seed3d/scripts/seed3d.sh get "$TASK_ID"
```

Inspect the response before automation. The helper returns the JSON without
assuming an artifact field. On an unsupported route or an unexpected response,
obtain the approved Seed3D API documentation instead of inventing a contract.

If the response uses the common task states, continue read-only checks for
`queued` or `running`; stop on `succeeded`, `failed`, `cancelled`, or `expired`.
Stop on unknown states and inspect the response. Use a bounded polling window,
such as one check every 15 seconds for at most 20 minutes. Generation can take
several minutes plus queue time. A local timeout is not task cancellation:
retain the ID and resume GET checks, not another submission.

Once successful, inspect the actual returned artifact URL and save the asset
promptly. Do not assume `content.file_url` or a particular retention window.
Download over HTTPS without the Ark Authorization header, validate any
redirect destination, and avoid private/local destinations. Report the task
ID, model, final status, settings, local asset path, and any remaining
verification gaps. A task ID alone is not a generated asset.

## Failures and Extensions

- On 401/403, check key validity and Seed3D approval without exposing the key.
- On 429, respect quota/backoff guidance. Do not resubmit an existing task.
- On POST timeouts, transport failures, or malformed responses, the service
  may already have accepted the task. Do not retry automatically. Investigate
  task history through the provider before authorizing another paid POST.
- The helper disables curl configuration files, redirects, URL globbing, and
  retries. It sends authorization over stdin, uses private temporary files,
  cleans them on exit, and redacts the key from diagnostics and responses.
- For multiple views, alternate quality/output settings, geometry-only,
  texture-only, UV preservation, or polygon counts, first obtain the approved
  Seed3D API schema. The overview establishes capabilities, not wire fields.
  Do not infer role names or reuse another model's payload.

## Offline Verification

```bash
bash -n .agents/skills/seed3d/scripts/seed3d.sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover \
  -s .agents/skills/seed3d/tests -v
```

The tests use synthetic credentials and a mock curl executable. They do not
call BytePlus, prove account access, or verify generated asset quality.
