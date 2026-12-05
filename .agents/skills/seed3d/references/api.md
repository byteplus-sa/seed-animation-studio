# Seed3D API Evidence

## Sources and Scope

Checked on **2026-12-02**:

1. [Dola-Seed3D-3.0 Product Overview](https://bytedance.larkoffice.com/wiki/HD9swXYdxiG4XQkjtmsc03cznLf),
   document revision 446. This is the source for product capabilities, approval
   requirements, quotas, and indicative pricing. It explicitly directs users
   to their BytePlus account team for API documentation.
2. The user's supplied curl request for `dola-seed3d-3-0-261128`. This is the
   source for the implemented submission payload below; it is not a complete
   schema or a successful live response.
3. [Retrieve a 3D generation task](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/shumei-get-3d-generation-task-api),
   public documentation revision 575, and the published OpenAPI identifier
   `content-generation-ContentGenerationTasks_get-shumei`. These establish
   the shared GET route and bearer authentication for **Hitem3d**, not a
   Seed3D-specific retrieval schema.

The published API catalog inspected here did not contain a Seed3D-specific
schema. Do not present inferred fields as verified. The helper's GET request
is a compatibility aid pending a real Seed3D response or approved API spec.

## Implemented Submission

```http
POST https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations/tasks
Content-Type: application/json
Authorization: Bearer $ARK_API_KEY
```

`$ARK_API_KEY` above denotes a runtime credential, never a literal header value.

```json
{
  "model": "dola-seed3d-3-0-261128",
  "content": [
    {
      "type": "image_url",
      "image_url": {
        "url": "https://arkdocs-en.tos-ap-southeast-1.volces.com/images/seed3d-3-0/seed3d-textured-reference"
      },
      "role": "front_view"
    }
  ],
  "texture": true,
  "geometry_quality": "medium",
  "texture_resolution": "4k",
  "file_format": "glb"
}
```

The helper substitutes only the image URL. JSON is built with jq, not shell
interpolation. These fixed settings deliberately match the supplied request.
Markdown backticks around URLs are formatting, not part of the URLs.

## Retrieval Compatibility

```http
GET https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations/tasks/{id}
Authorization: Bearer $ARK_API_KEY
```

The Seed3D overview confirms asynchronous creation followed by task-ID
retrieval. The exact URL above comes from the shared Hitem3d task contract.
That contract describes `queued`, `running`, `succeeded`, `failed`,
`cancelled`, and `expired`, and a `content.file_url` artifact. **Do not assume
Seed3D shares the artifact field or the Hitem3d 24-hour retention rule.**
Preserve and inspect the full Seed3D response before extracting output URLs.

The helper uses a 10-second connection timeout and a 120-second timeout per
HTTP request. These are client safeguards, not generation deadlines.

## Product Capabilities

The overview lists:

| Capability | Product-level support |
| --- | --- |
| Reference images | 1-6 views |
| Geometry effort | Low, Medium, High, XHigh, Ultra |
| Textures | 4K or 8K PBR |
| Separate stages | Geometry-only and texture generation on existing geometry |
| Geometry controls | Polygon count; surface detail at High, XHigh, Ultra |
| Texture controls | Preserve an existing UV layout |
| Output | GLB, OBJ, USD, USDZ, FBX, STL, 3MF |
| STL limitation | Tasks without textures only |
| Access | Approval required; not generally available |
| Account/model concurrency | Up to 3 simultaneous tasks |
| Task creation rate | Up to 60 tasks per minute |

Task types share concurrency and RPM quotas. These limits are source values,
not a guarantee of current account entitlements.

Do not infer API enum spelling from display labels, multi-view role values
from `front_view`, or mesh/UV/polygon field names from product descriptions.
The included helper covers only the single-image textured GLB request.

## Indicative Pricing

The overview lists **USD 0.012 per 1,000 tokens**:

| Component | Tokens | Listed USD |
| --- | ---: | ---: |
| Low geometry | 14,000 | 0.168 |
| Medium geometry | 18,000 | 0.216 |
| High geometry | 34,000 | 0.408 |
| XHigh geometry | 42,000 | 0.504 |
| Ultra geometry | 182,000 | 2.184 |
| 4K textures | 24,000 | 0.288 |
| 8K textures | 36,000 | 0.432 |

Combined generation sums geometry and texture usage. The helper's request
therefore corresponds to **42,000 tokens / USD 0.504** at the listed rates.
Account discounts, billing terms, and future changes require separate
confirmation. Never promise a charge or initiate a paid test just to validate
the skill.
