#!/usr/bin/env bash
set +x
set -euo pipefail
umask 077

endpoint='https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations/tasks'
model='dola-seed3d-3-0-261128'

fail() {
  printf 'seed3d: %s\n' "$1" >&2
  exit 1
}

usage() {
  printf '%s\n' \
    'Usage: seed3d.sh submit HTTPS_IMAGE_URL [--dry-run]' \
    '       seed3d.sh get TASK_ID' \
    '       seed3d.sh --help' \
    '' \
    'Submit uses Seed3D 3.0, front_view, medium geometry, 4k texture, and GLB.' \
    'Dry run prints the request JSON without credentials or network access.' \
    'Authentication: ARK_API_KEY, then the project-root .env.' \
    'SEED3D_ENV_FILE selects another dotenv file when ARK_API_KEY is unset.' \
    'Get uses the shared ModelArk task route; Seed3D live verification is pending.'
}

trim() {
  local value=$1
  value="${value#"${value%%[![:space:]]*}"}"
  value="${value%"${value##*[![:space:]]}"}"
  printf '%s' "$value"
}

load_api_key() {
  local env_file line value matches=0
  local assignment='^[[:space:]]*(export[[:space:]]+)?ARK_API_KEY[[:space:]]*=(.*)$'
  local token_pattern='^[A-Za-z0-9._~+/=-]+$'
  if [[ ! ${ARK_API_KEY+x} ]]; then
    env_file=${SEED3D_ENV_FILE:-"$(dirname "${BASH_SOURCE[0]}")/../../../../.env"}
    [[ -f "$env_file" && -r "$env_file" ]] ||
      fail 'Set ARK_API_KEY or add it to the project .env (see .env.example).'
    ARK_API_KEY=''
    while IFS= read -r line || [[ -n "$line" ]]; do
      line="${line%$'\r'}"
      if [[ "$line" =~ $assignment ]]; then
        matches=$((matches + 1))
        [[ $matches -eq 1 ]] || fail 'Duplicate ARK_API_KEY entries in dotenv file.'
        value=$(trim "${BASH_REMATCH[2]}")
        case "$value" in
          \"*\") value="${value:1:${#value}-2}" ;;
          \'*\') value="${value:1:${#value}-2}" ;;
        esac
        ARK_API_KEY=$value
      fi
    done < "$env_file"
  fi
  [[ -n "$ARK_API_KEY" ]] || fail 'ARK_API_KEY is empty or missing.'
  [[ "$ARK_API_KEY" =~ $token_pattern ]] ||
    fail 'ARK_API_KEY contains invalid bearer-token characters.'
  export -n ARK_API_KEY
}

validate_image_url() {
  case "$1" in
    *"'"*|*'"'*|*'`'*|*'#'*|*\\*)
      fail 'Use a clean HTTPS image URL without quotes, backticks, backslashes, or fragments.'
      ;;
  esac
  jq -en --arg url "$1" '
    $url |
    test("^https://(\\[[0-9A-Fa-f:]+\\]|[A-Za-z0-9]([A-Za-z0-9.-]*[A-Za-z0-9])?)(:[0-9]{1,5})?([/?].*)?$")
    and (test("[\\s\\p{C}]") | not)
  ' >/dev/null || fail 'Use an HTTPS image URL with a host, no userinfo, and no whitespace.'
}

create_payload() {
  jq -n --arg model "$model" --arg image_url "$1" '{
    model: $model,
    content: [{
      type: "image_url",
      image_url: {url: $image_url},
      role: "front_view"
    }],
    texture: true,
    geometry_quality: "medium",
    texture_resolution: "4k",
    file_format: "glb"
  }'
}

redact() {
  local value=${1//"Bearer $ARK_API_KEY"/Bearer [REDACTED]}
  if [[ ${#ARK_API_KEY} -ge 8 ]]; then
    value=${value//"$ARK_API_KEY"/[REDACTED]}
  else
    value=${value//"\"$ARK_API_KEY\""/\"[REDACTED]\"}
  fi
  printf '%s\n' "$value"
}

[[ $# -gt 0 ]] || { usage >&2; exit 2; }
action=$1
shift
case "$action" in
  --help)
    [[ $# -eq 0 ]] || fail '--help does not accept arguments.'
    usage
    exit 0
    ;;
  submit)
    [[ $# -eq 1 || ( $# -eq 2 && "$2" == '--dry-run' ) ]] ||
      fail 'Expected submit HTTPS_IMAGE_URL [--dry-run].'
    command -v jq >/dev/null || fail 'jq is required.'
    validate_image_url "$1"
    payload=$(create_payload "$1")
    if [[ $# -eq 2 ]]; then
      printf '%s\n' "$payload"
      exit 0
    fi
    method=POST
    ;;
  get)
    [[ $# -eq 1 ]] || fail 'Expected get TASK_ID.'
    task_pattern='^[A-Za-z0-9][A-Za-z0-9_-]{0,199}$'
    [[ "$1" =~ $task_pattern ]] || fail 'Invalid task ID.'
    endpoint="$endpoint/$1"
    method=GET
    ;;
  *) fail 'Unknown command. Use --help.' ;;
esac

command -v jq >/dev/null || fail 'jq is required.'
command -v curl >/dev/null || fail 'curl 7.76 or newer is required.'
load_api_key
workdir=$(mktemp -d "${TMPDIR:-/tmp}/seed3d.XXXXXX")
trap 'rm -rf -- "$workdir"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

curl_arguments=(
  --disable
  --silent
  --show-error
  --fail-with-body
  --globoff
  --proto '=https'
  --connect-timeout 10
  --max-time 120
  --request "$method"
  --header @-
  --header 'Content-Type: application/json'
  --output "$workdir/response.json"
  --write-out '%{http_code}'
)
if [[ "$method" == POST ]]; then
  printf '%s\n' "$payload" > "$workdir/request.json"
  curl_arguments+=(--data-binary "@$workdir/request.json")
fi
curl_arguments+=("$endpoint")

: > "$workdir/response.json"
if http_status=$(printf 'Authorization: Bearer %s\n' "$ARK_API_KEY" |
  curl "${curl_arguments[@]}" 2> "$workdir/curl-error.txt"); then
  :
else
  redact "$(<"$workdir/curl-error.txt")" >&2
  redact "$(<"$workdir/response.json")" >&2
  fail 'Request failed. A POST may already have created a task; do not blindly resubmit.'
fi

response=$(redact "$(<"$workdir/response.json")")
if [[ ! "$http_status" =~ ^2[0-9][0-9]$ ]]; then
  printf '%s\n' "$response" >&2
  fail 'Expected a successful HTTP 2xx response. No redirect or retry was attempted.'
fi
printf '%s\n' "$response" |
  jq -se 'length == 1 and (.[0] | type == "object")' >/dev/null 2>&1 ||
  fail 'Expected one JSON response object. Do not blindly resubmit a POST.'
if printf '%s\n' "$response" | jq -e '.error != null' >/dev/null; then
  printf '%s\n' "$response" | jq . >&2
  fail 'The API returned an error.'
fi
printf '%s\n' "$response" | jq .
