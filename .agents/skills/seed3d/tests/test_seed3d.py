import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

HELPER = Path(__file__).resolve().parents[1] / "scripts" / "seed3d.sh"
ENDPOINT = "https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations/tasks"
MODEL = "dola-seed3d-3-0-261128"
IMAGE_URL = "https://images.example.invalid/front.png"
TASK_ID = "task-Seed3D_123"
TOKEN = "synthetic.Seed3D_token~+/=-0123456789"
FILE_TOKEN = "synthetic.file-token_123"
RESPONSE = {"id": TASK_ID, "status": "queued"}


MOCK_CURL = r"""
import json
import os
from pathlib import Path
import sys


arguments = sys.argv[1:]
standard_input = sys.stdin.read()
bodies = []
output_path = None
write_out = ""
index = 0
while index < len(arguments):
    argument = arguments[index]
    option, separator, inline_value = argument.partition("=")
    options_with_values = {
        "-d", "--data", "--data-raw", "--data-binary", "--json",
        "-o", "--output", "-w", "--write-out",
    }
    if option not in options_with_values:
        index += 1
        continue
    if separator:
        value = inline_value
    else:
        index += 1
        if index >= len(arguments):
            sys.stderr.write("mock curl: missing option value\n")
            sys.exit(2)
        value = arguments[index]
    if option in {"-o", "--output"}:
        output_path = value
    elif option in {"-w", "--write-out"}:
        write_out = value
    else:
        if value.startswith("@") and option != "--data-raw":
            body = (
                standard_input
                if value == "@-"
                else Path(value[1:]).read_text(encoding="utf-8")
            )
        else:
            body = value
        bodies.append(body)
    index += 1

with open(os.environ["SEED3D_TEST_CURL_LOG"], "a", encoding="utf-8") as log:
    log.write(json.dumps({
        "argv": arguments,
        "stdin": standard_input,
        "bodies": bodies,
    }) + "\n")

response = os.environ.get("SEED3D_TEST_CURL_RESPONSE", "{}")
if output_path and output_path != "-":
    Path(output_path).write_text(response, encoding="utf-8")
else:
    sys.stdout.write(response)
status = os.environ.get("SEED3D_TEST_HTTP_STATUS", "200")
sys.stdout.write(
    write_out.replace("%{http_code}", status)
    .replace("%{response_code}", status)
    .replace(r"\n", "\n")
)
sys.stderr.write(os.environ.get("SEED3D_TEST_CURL_STDERR", ""))
sys.exit(int(os.environ.get("SEED3D_TEST_CURL_EXIT", "0")))
"""


class Seed3DContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not HELPER.is_file():
            raise AssertionError(f"Seed3D helper does not exist: {HELPER}")

    def setUp(self):
        temporary_directory = tempfile.TemporaryDirectory(prefix="seed3d-unittest-")
        self.addCleanup(temporary_directory.cleanup)
        self.root = Path(temporary_directory.name)
        self.project = self.root / "disposable project"
        scripts = self.project / ".agents" / "skills" / "seed3d" / "scripts"
        scripts.mkdir(parents=True)
        self.helper = scripts / "seed3d.sh"
        shutil.copyfile(HELPER, self.helper)
        self.working_directory = self.root / "unrelated working directory"
        self.working_directory.mkdir()
        self.home = self.root / "home"
        self.home.mkdir()
        self.scratch = self.root / "temporary files"
        self.scratch.mkdir()
        self.binary_directory = self.root / "bin"
        self.binary_directory.mkdir()
        self.curl_log = self.root / "curl-calls.jsonl"
        mock_curl = self.binary_directory / "curl"
        mock_curl.write_text(
            f"#!{sys.executable}\n" + textwrap.dedent(MOCK_CURL),
            encoding="utf-8",
        )
        mock_curl.chmod(0o700)
        self.environment = {
            "PATH": os.pathsep.join(
                [
                    str(self.binary_directory),
                    str(Path(sys.executable).parent),
                    "/usr/bin",
                    "/bin",
                    "/usr/sbin",
                    "/sbin",
                ]
            ),
            "HOME": str(self.home),
            "TMPDIR": str(self.scratch),
            "TMP": str(self.scratch),
            "TEMP": str(self.scratch),
            "LC_ALL": "C",
            "PYTHONDONTWRITEBYTECODE": "1",
            "SEED3D_TEST_CURL_LOG": str(self.curl_log),
            "SEED3D_TEST_CURL_RESPONSE": json.dumps(RESPONSE),
        }
        self.tokens = {TOKEN, FILE_TOKEN}

    def run_helper(self, *arguments, environment=None, cwd=None):
        if self.curl_log.exists():
            self.curl_log.unlink()
        process_environment = dict(self.environment)
        process_environment.update(environment or {})
        previous_paths = set(self.root.rglob("*"))
        result = subprocess.run(
            ["/bin/bash", str(self.helper), *arguments],
            cwd=cwd or self.working_directory,
            env=process_environment,
            input="",
            text=True,
            capture_output=True,
            timeout=10,
            check=False,
        )
        remaining_files = sorted(
            str(path.relative_to(self.scratch))
            for path in self.scratch.rglob("*")
        )
        self.assertEqual(remaining_files, [], "Helper leaked temporary files")
        unexpected_paths = set(self.root.rglob("*")) - previous_paths - {self.curl_log}
        self.assertEqual(unexpected_paths, set(), "Helper left unexpected artifacts")
        tokens = self.tokens | {process_environment.get("ARK_API_KEY", "")}
        for token in tokens:
            if len(token) < 8:
                continue
            self.assertNotIn(token, result.stdout + result.stderr)
        return result

    def write_dotenv(self, contents, path=None):
        path = path or self.project / ".env"
        path.write_bytes(contents.encode("utf-8"))
        return path

    def curl_calls(self):
        if not self.curl_log.exists():
            return []
        return [
            json.loads(line)
            for line in self.curl_log.read_text(encoding="utf-8").splitlines()
        ]

    def assert_success(self, result, expected=RESPONSE):
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        try:
            value = json.loads(result.stdout)
        except ValueError as error:
            self.fail(f"stdout is not one JSON object: {result.stdout!r}: {error}")
        self.assertIsInstance(value, dict)
        self.assertEqual(value, expected)
        return value

    def assert_rejected_before_curl(self, result):
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(self.curl_calls(), [])

    def option_values(self, arguments, *names):
        values = []
        for index, argument in enumerate(arguments):
            if argument in names:
                self.assertLess(index + 1, len(arguments))
                values.append(arguments[index + 1])
            else:
                for name in names:
                    if argument.startswith(name + "="):
                        values.append(argument[len(name) + 1:])
        return values

    def expected_payload(self, image_url=IMAGE_URL):
        return {
            "model": MODEL,
            "content": [
                {
                    "type": "image_url",
                    "image_url": {"url": image_url},
                    "role": "front_view",
                }
            ],
            "texture": True,
            "geometry_quality": "medium",
            "texture_resolution": "4k",
            "file_format": "glb",
        }

    def assert_request(self, token=TOKEN, task_id=None, image_url=IMAGE_URL):
        calls = self.curl_calls()
        self.assertEqual(len(calls), 1, "Expected exactly one curl invocation")
        call = calls[0]
        arguments = call["argv"]
        self.assertTrue(arguments)
        self.assertEqual(arguments[0], "--disable")
        self.assertEqual(self.option_values(arguments, "--proto"), ["=https"])
        self.assertIn("--fail-with-body", arguments)
        headers = self.option_values(arguments, "--header", "-H")
        self.assertIn("@-", headers)
        self.assertFalse(
            any(header.lower().startswith("authorization:") for header in headers)
        )
        for argument in arguments:
            self.assertNotIn(f"Bearer {token}", argument)
            if len(token) >= 8:
                self.assertNotIn(token, argument)
            self.assertFalse(argument.startswith("--retry"), argument)
            self.assertNotIn(
                argument.split("=", 1)[0],
                {"--location", "--location-trusted", "--config", "-K", "-L"},
            )
            if argument.startswith("-") and not argument.startswith("--"):
                self.assertNotIn("L", argument)
        authorization = [
            line.split(":", 1)[1].strip()
            for line in call["stdin"].splitlines()
            if line.lower().startswith("authorization:")
        ]
        self.assertEqual(authorization, [f"Bearer {token}"])
        urls = [
            argument
            for argument in arguments
            if argument.startswith(("https://", "http://"))
        ]
        urls.extend(
            argument.split("=", 1)[1]
            for argument in arguments
            if argument.startswith("--url=")
        )
        expected_endpoint = ENDPOINT if task_id is None else f"{ENDPOINT}/{task_id}"
        self.assertEqual(urls, [expected_endpoint])
        methods = self.option_values(arguments, "--request", "-X")
        if task_id is None:
            self.assertEqual(methods or ["POST" if call["bodies"] else "GET"], ["POST"])
            self.assertEqual(len(call["bodies"]), 1)
            self.assertEqual(json.loads(call["bodies"][0]), self.expected_payload(image_url))
            self.assertTrue(
                any(
                    header.lower().replace(" ", "") == "content-type:application/json"
                    for header in headers + call["stdin"].splitlines()
                )
                or "--json" in arguments
            )
        else:
            self.assertEqual(methods or ["GET"], ["GET"])
            self.assertEqual(call["bodies"], [])
        return call

    def test_help_succeeds_without_credentials_or_curl(self):
        result = self.run_helper("--help")
        self.assertEqual(result.returncode, 0, result.stderr)
        for text in ("submit", "get", "--dry-run"):
            self.assertIn(text, result.stdout)
        self.assertEqual(self.curl_calls(), [])

    def test_dry_run_prints_the_pinned_payload_without_credentials(self):
        result = self.run_helper("submit", IMAGE_URL, "--dry-run")
        payload = self.assert_success(result, self.expected_payload())
        self.assertIs(payload["texture"], True)
        self.assertEqual(self.curl_calls(), [])

    def test_dry_run_ignores_invalid_credentials_and_missing_env_file(self):
        result = self.run_helper(
            "submit",
            IMAGE_URL,
            "--dry-run",
            environment={
                "ARK_API_KEY": "invalid token\n",
                "SEED3D_ENV_FILE": str(self.root / "missing.env"),
            },
        )
        self.assert_success(result, self.expected_payload())
        self.assertEqual(self.curl_calls(), [])

    def test_submit_uses_post_pinned_payload_and_stdin_authorization(self):
        result = self.run_helper("submit", IMAGE_URL, environment={"ARK_API_KEY": TOKEN})
        self.assert_success(result)
        self.assert_request()

    def test_get_uses_get_task_endpoint_and_preserves_response_object(self):
        response = {
            "id": TASK_ID,
            "status": "succeeded",
            "output": {"model_url": "https://assets.example.invalid/model.glb"},
        }
        result = self.run_helper(
            "get",
            TASK_ID,
            environment={
                "ARK_API_KEY": TOKEN,
                "SEED3D_TEST_CURL_RESPONSE": json.dumps(response),
            },
        )
        self.assert_success(result, response)
        self.assert_request(task_id=TASK_ID)

    def test_endpoint_is_not_overridden_by_environment(self):
        result = self.run_helper(
            "submit",
            IMAGE_URL,
            environment={
                "ARK_API_KEY": TOKEN,
                "ARK_BASE_URL": "https://attacker.invalid",
                "ARK_API_BASE_URL": "https://attacker.invalid",
                "ARK_API_URL": "https://attacker.invalid",
                "SEED3D_ENDPOINT": "https://attacker.invalid",
                "SEED3D_BASE_URL": "https://attacker.invalid",
            },
        )
        self.assert_success(result)
        self.assert_request()

    def test_malformed_arguments_are_rejected_before_curl(self):
        cases = [
            (),
            ("unknown",),
            ("--dry-run",),
            ("submit",),
            ("submit", "--dry-run"),
            ("submit", IMAGE_URL, "--unknown"),
            ("submit", IMAGE_URL, "extra"),
            ("submit", IMAGE_URL, "--dry-run", "extra"),
            ("submit", IMAGE_URL, "--dry-run", "--dry-run"),
            ("get",),
            ("get", TASK_ID, "extra"),
            ("get", TASK_ID, "--dry-run"),
            ("--help", "extra"),
        ]
        for arguments in cases:
            with self.subTest(arguments=arguments):
                result = self.run_helper(*arguments, environment={"ARK_API_KEY": TOKEN})
                self.assert_rejected_before_curl(result)

    def test_valid_https_urls_preserve_query_encoding_ports_and_hosts(self):
        urls = [
            IMAGE_URL,
            "https://example.invalid",
            "https://localhost:8443/front.png",
            "https://127.0.0.1/front.png",
            "https://[2001:db8::1]:8443/front.png",
            "https://images.example.invalid/front%20view.png?a=1&b=x%2Fy&sig=a+b=",
            "https://images.example.invalid/image?email=a@b",
        ]
        for image_url in urls:
            with self.subTest(image_url=image_url):
                result = self.run_helper(
                    "submit", image_url, environment={"ARK_API_KEY": TOKEN}
                )
                self.assert_success(result)
                self.assert_request(image_url=image_url)

    def test_invalid_image_urls_are_rejected_for_live_and_dry_run(self):
        urls = [
            "",
            "http://images.example.invalid/front.png",
            "ftp://images.example.invalid/front.png",
            "file:///tmp/front.png",
            "//images.example.invalid/front.png",
            "images.example.invalid/front.png",
            "https://",
            "https:///front.png",
            "https://?image=front.png",
            "https://:443/front.png",
            "https://[invalid]/front.png",
            "https://user@images.example.invalid/front.png",
            "https://user:password@images.example.invalid/front.png",
            "https://images.example.invalid/front.png#view",
            "https://images.example.invalid/front.png#",
            "https://images.example.invalid/front view.png",
            "https://images.example.invalid/front\tview.png",
            "https://images.example.invalid/front\nview.png",
            "https://images.example.invalid/front\rview.png",
            "https://images.example.invalid/front\u00a0view.png",
            " https://images.example.invalid/front.png",
            "https://images.example.invalid/front.png ",
            'https://images.example.invalid/"front".png',
            "https://images.example.invalid/'front'.png",
            "https://images.example.invalid/`id`.png",
            "--help",
        ]
        for image_url in urls:
            for dry_run in (False, True):
                with self.subTest(image_url=image_url, dry_run=dry_run):
                    arguments = ["submit", image_url]
                    if dry_run:
                        arguments.append("--dry-run")
                    result = self.run_helper(
                        *arguments, environment={"ARK_API_KEY": TOKEN}
                    )
                    self.assert_rejected_before_curl(result)

    def test_valid_task_id_boundaries(self):
        for task_id in ("a", "0", TASK_ID, "a" * 200, "9" + "_-" * 99 + "_"):
            with self.subTest(task_id=task_id):
                result = self.run_helper(
                    "get", task_id, environment={"ARK_API_KEY": TOKEN}
                )
                self.assert_success(result)
                self.assert_request(task_id=task_id)

    def test_invalid_task_ids_are_rejected_before_curl(self):
        task_ids = [
            "", "a" * 201, "-task", "_task", "task.id", "task/id", "../task",
            "task?query=1", "task#fragment", "task%2Fid", "task id",
            "task\tid", "task\nid", "task\rid", "task:id", "task;id",
            "task|id", "task&other", "task$(id)", "task`id`", '"task"',
            "'task'", "t\u00e2sk", "https://example.invalid/task", "--help",
        ]
        for task_id in task_ids:
            with self.subTest(task_id=task_id):
                result = self.run_helper(
                    "get", task_id, environment={"ARK_API_KEY": TOKEN}
                )
                self.assert_rejected_before_curl(result)

    def test_missing_credentials_are_rejected_for_both_commands(self):
        for arguments in (("submit", IMAGE_URL), ("get", TASK_ID)):
            with self.subTest(arguments=arguments):
                self.assert_rejected_before_curl(self.run_helper(*arguments))

    def test_environment_key_precedes_default_dotenv(self):
        self.write_dotenv(f"ARK_API_KEY={FILE_TOKEN}\n")
        result = self.run_helper("submit", IMAGE_URL, environment={"ARK_API_KEY": TOKEN})
        self.assert_success(result)
        self.assert_request()

    def test_environment_key_precedes_explicit_missing_or_invalid_dotenv(self):
        invalid_file = self.write_dotenv(
            "ARK_API_KEY=first\nARK_API_KEY=second\n", self.root / "invalid.env"
        )
        for path in (invalid_file, self.root / "missing.env", self.home):
            with self.subTest(path=path):
                result = self.run_helper(
                    "get",
                    TASK_ID,
                    environment={"ARK_API_KEY": TOKEN, "SEED3D_ENV_FILE": str(path)},
                )
                self.assert_success(result)
                self.assert_request(task_id=TASK_ID)

    def test_empty_or_invalid_environment_key_never_falls_back_to_dotenv(self):
        self.write_dotenv(f"ARK_API_KEY={FILE_TOKEN}\n")
        explicit_file = self.write_dotenv(
            f"ARK_API_KEY={FILE_TOKEN}\n", self.root / "explicit.env"
        )
        for key in ("", " ", "bad token", "bad\nheader", "bad:token"):
            for explicit in (False, True):
                with self.subTest(key=key, explicit=explicit):
                    environment = {"ARK_API_KEY": key}
                    if explicit:
                        environment["SEED3D_ENV_FILE"] = str(explicit_file)
                    result = self.run_helper("submit", IMAGE_URL, environment=environment)
                    self.assert_rejected_before_curl(result)

    def test_environment_token_accepts_the_complete_bearer_character_set(self):
        keys = [
            TOKEN,
            "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789._~+/=-",
            "a",
            "=",
        ]
        for key in keys:
            with self.subTest(key=key):
                result = self.run_helper("get", TASK_ID, environment={"ARK_API_KEY": key})
                self.assert_success(result)
                self.assert_request(token=key, task_id=TASK_ID)

    def test_invalid_environment_tokens_are_rejected_before_curl(self):
        keys = [
            " leading", "trailing ", "two words", "tab\tkey", "new\nline",
            "return\rkey", "colon:key", "semi;colon", "percent%key",
            "dollar$key", "back\\slash", "double\"quote", "single'quote",
            "back`tick", "paren(key)", "hash#key", "nonascii\u00e9",
        ]
        for key in keys:
            with self.subTest(key=key):
                result = self.run_helper("get", TASK_ID, environment={"ARK_API_KEY": key})
                self.assert_rejected_before_curl(result)

    def test_default_project_dotenv_is_independent_of_working_directory(self):
        self.write_dotenv(f"ARK_API_KEY={FILE_TOKEN}\n")
        self.write_dotenv("ARK_API_KEY=wrong.cwd.key\n", self.working_directory / ".env")
        self.write_dotenv("ARK_API_KEY=wrong.home.key\n", self.home / ".env")
        for cwd in (self.working_directory, self.project, self.helper.parent):
            with self.subTest(cwd=cwd):
                result = self.run_helper("get", TASK_ID, cwd=cwd)
                self.assert_success(result)
                self.assert_request(token=FILE_TOKEN, task_id=TASK_ID)

    def test_explicit_env_file_precedes_default_project_dotenv(self):
        self.write_dotenv("ARK_API_KEY=wrong.default.key\n")
        path = self.write_dotenv(
            f"ARK_API_KEY={FILE_TOKEN}\n", self.root / "selected credentials.env"
        )
        result = self.run_helper(
            "submit", IMAGE_URL, environment={"SEED3D_ENV_FILE": str(path)}
        )
        self.assert_success(result)
        self.assert_request(token=FILE_TOKEN)

    def test_missing_explicit_env_file_does_not_fall_back(self):
        self.write_dotenv(f"ARK_API_KEY={FILE_TOKEN}\n")
        for path in (self.root / "missing.env", self.home):
            with self.subTest(path=path):
                result = self.run_helper(
                    "get", TASK_ID, environment={"SEED3D_ENV_FILE": str(path)}
                )
                self.assert_rejected_before_curl(result)

    def test_dotenv_supports_spaces_export_quotes_crlf_and_no_final_newline(self):
        lines = [
            f"ARK_API_KEY={TOKEN}\n",
            f"ARK_API_KEY={TOKEN}",
            f"  ARK_API_KEY = {TOKEN}  \n",
            f"export ARK_API_KEY={TOKEN}\n",
            f"\texport\tARK_API_KEY\t=\t{TOKEN}\t\r\n",
            f"ARK_API_KEY='{TOKEN}'\n",
            f'ARK_API_KEY="{TOKEN}"\r\n',
            f"  export ARK_API_KEY = '{TOKEN}'  \r\n",
            f'  export ARK_API_KEY = "{TOKEN}"  \r\n',
        ]
        for line in lines:
            with self.subTest(line=line):
                self.write_dotenv("# Example configuration\r\nOTHER_KEY=ignored\r\n" + line)
                result = self.run_helper("submit", IMAGE_URL)
                self.assert_success(result)
                self.assert_request()

    def test_dotenv_ignores_other_names_and_commented_entries(self):
        self.write_dotenv(
            "# ARK_API_KEY=commented\n"
            "SEED3D_API_KEY=wrong.seed3d.key\n"
            "OTHER_ARK_API_KEY=wrong.prefixed.key\n"
            "ARK_API_KEY_SUFFIX=wrong.suffixed.key\n"
            "ark_api_key=wrong.case.key\n"
            f"ARK_API_KEY={FILE_TOKEN}\n"
        )
        result = self.run_helper("get", TASK_ID)
        self.assert_success(result)
        self.assert_request(token=FILE_TOKEN, task_id=TASK_ID)

    def test_dotenv_does_not_accept_other_credential_names(self):
        self.write_dotenv(
            "# ARK_API_KEY=commented\n"
            "SEED3D_API_KEY=wrong.seed3d.key\n"
            "OTHER_ARK_API_KEY=wrong.prefixed.key\n"
            "ARK_API_KEY_SUFFIX=wrong.suffixed.key\n"
            "ark_api_key=wrong.case.key\n"
        )
        self.assert_rejected_before_curl(self.run_helper("get", TASK_ID))

    def test_dotenv_rejects_duplicate_keys_even_when_values_match(self):
        contents = [
            f"ARK_API_KEY={TOKEN}\nARK_API_KEY={TOKEN}\n",
            f"ARK_API_KEY={TOKEN}\nARK_API_KEY={FILE_TOKEN}\n",
            f"ARK_API_KEY={TOKEN}\n export ARK_API_KEY = '{FILE_TOKEN}'\r\n",
            f"ARK_API_KEY=\nARK_API_KEY={TOKEN}\n",
            f"ARK_API_KEY={TOKEN}\nARK_API_KEY=\n",
        ]
        for content in contents:
            with self.subTest(content=content):
                self.write_dotenv(content)
                self.assert_rejected_before_curl(self.run_helper("submit", IMAGE_URL))

    def test_dotenv_rejects_missing_empty_malformed_and_invalid_keys(self):
        contents = [
            "", "# No key\n", "ARK_API_KEY\n", "ARK_API_KEY=\n",
            "ARK_API_KEY=   \r\n", "ARK_API_KEY=''\n", 'ARK_API_KEY=""\n',
            "ARK_API_KEY='unterminated\n", 'ARK_API_KEY="unterminated\n',
            "ARK_API_KEY='wrong-end\"\n", 'ARK_API_KEY="wrong-end\'\n',
            "ARK_API_KEY=' token '\n", 'ARK_API_KEY="two words"\n',
            "ARK_API_KEY=invalid:token\n", "ARK_API_KEY=invalid%token\n",
            'ARK_API_KEY="token"trailing\n', "ARK_API_KEY=nonascii\u00e9\n",
        ]
        for content in contents:
            with self.subTest(content=content):
                self.write_dotenv(content)
                self.assert_rejected_before_curl(self.run_helper("get", TASK_ID))

    def test_dotenv_does_not_interpolate_environment_or_other_assignments(self):
        for value in ("$OTHER_TOKEN", "${OTHER_TOKEN}", '"$OTHER_TOKEN"', "'${OTHER_TOKEN}'"):
            with self.subTest(value=value):
                self.write_dotenv(f"OTHER_TOKEN={FILE_TOKEN}\nARK_API_KEY={value}\n")
                result = self.run_helper(
                    "submit", IMAGE_URL, environment={"OTHER_TOKEN": FILE_TOKEN}
                )
                self.assert_rejected_before_curl(result)

    def test_dotenv_never_executes_shell_assignments_or_commands(self):
        marker = self.root / "executed"
        contents = [
            f'OTHER="$(touch {marker})"\nARK_API_KEY={FILE_TOKEN}\n',
            f"OTHER=`touch {marker}`\nARK_API_KEY={FILE_TOKEN}\n",
            f"touch {marker}\nARK_API_KEY={FILE_TOKEN}\n",
            f"ARK_API_KEY={FILE_TOKEN}\nPATH=/nonexistent\n",
        ]
        for content in contents:
            with self.subTest(content=content):
                self.write_dotenv(content)
                result = self.run_helper("get", TASK_ID)
                self.assertFalse(marker.exists(), "dotenv executed shell content")
                self.assert_success(result)
                self.assert_request(token=FILE_TOKEN, task_id=TASK_ID)

    def test_credential_command_substitution_is_rejected_without_execution(self):
        marker = self.root / "executed"
        values = [
            f"$(touch {marker})",
            f"`touch {marker}`",
            f'{TOKEN};touch {marker}',
        ]
        for value in values:
            for source in ("environment", "dotenv"):
                with self.subTest(value=value, source=source):
                    environment = {}
                    if source == "environment":
                        environment["ARK_API_KEY"] = value
                    else:
                        self.write_dotenv(f'ARK_API_KEY="{value}"\n')
                    result = self.run_helper("get", TASK_ID, environment=environment)
                    self.assertFalse(marker.exists(), "Credential executed shell content")
                    self.assert_rejected_before_curl(result)

    def test_arguments_never_execute_shell_injection(self):
        marker = self.root / "executed"
        arguments = [
            ("submit", f"https://example.invalid/$(touch {marker})"),
            ("submit", f"https://example.invalid/`touch {marker}`"),
            ("submit", f'https://example.invalid/";touch {marker};"'),
            ("get", f"task;touch {marker}"),
            ("get", f"task$(touch {marker})"),
            ("get", f"task`touch {marker}`"),
        ]
        for argument_list in arguments:
            with self.subTest(arguments=argument_list):
                result = self.run_helper(
                    *argument_list, environment={"ARK_API_KEY": TOKEN}
                )
                self.assertFalse(marker.exists(), "Argument executed shell content")
                self.assert_rejected_before_curl(result)

    def test_valid_url_shell_metacharacters_are_sent_literally(self):
        marker = self.root / "executed"
        image_url = f"https://example.invalid/$(touch${{IFS}}{marker})"
        result = self.run_helper(
            "submit", image_url, environment={"ARK_API_KEY": TOKEN}
        )
        self.assertFalse(marker.exists(), "URL executed command substitution")
        self.assert_success(result)
        self.assert_request(image_url=image_url)

    def test_transport_and_http_failures_are_nonzero_without_retries(self):
        for exit_code, http_status in ((7, "000"), (22, "401"), (28, "000"), (35, "000")):
            for arguments in (("submit", IMAGE_URL), ("get", TASK_ID)):
                with self.subTest(exit_code=exit_code, arguments=arguments):
                    result = self.run_helper(
                        *arguments,
                        environment={
                            "ARK_API_KEY": TOKEN,
                            "SEED3D_TEST_CURL_EXIT": str(exit_code),
                            "SEED3D_TEST_HTTP_STATUS": http_status,
                            "SEED3D_TEST_CURL_STDERR": "synthetic curl failure\n",
                        },
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assert_request(
                        task_id=TASK_ID if arguments[0] == "get" else None
                    )

    def test_empty_malformed_non_object_or_multiple_json_responses_fail(self):
        responses = [
            "", "not json", "<html>upstream unavailable</html>", '{"id":',
            "null", "true", "42", '"text"', "[]", "[{}]", "{}\n{}",
        ]
        for response in responses:
            for arguments in (("submit", IMAGE_URL), ("get", TASK_ID)):
                with self.subTest(response=response, arguments=arguments):
                    result = self.run_helper(
                        *arguments,
                        environment={
                            "ARK_API_KEY": TOKEN,
                            "SEED3D_TEST_CURL_RESPONSE": response,
                        },
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assert_request(
                        task_id=TASK_ID if arguments[0] == "get" else None
                    )

    def test_api_error_objects_fail_even_with_successful_transport(self):
        responses = [
            {"error": {"code": "InvalidApiKey", "message": "Invalid synthetic key"}},
            {"error": {"code": "RateLimitExceeded", "message": "Try later"}},
            {"error": {"code": "InternalError", "message": "Synthetic failure"}},
        ]
        for response in responses:
            for arguments in (("submit", IMAGE_URL), ("get", TASK_ID)):
                with self.subTest(response=response, arguments=arguments):
                    result = self.run_helper(
                        *arguments,
                        environment={
                            "ARK_API_KEY": TOKEN,
                            "SEED3D_TEST_CURL_RESPONSE": json.dumps(response),
                        },
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assert_request(
                        task_id=TASK_ID if arguments[0] == "get" else None
                    )

    def test_non_success_http_status_is_rejected_without_following_redirects(self):
        for status in ("301", "302", "307", "308", "401", "500"):
            with self.subTest(status=status):
                result = self.run_helper(
                    "submit",
                    IMAGE_URL,
                    environment={
                        "ARK_API_KEY": TOKEN,
                        "SEED3D_TEST_HTTP_STATUS": status,
                    },
                )
                self.assertNotEqual(result.returncode, 0)
                self.assert_request()

    def test_echoed_credentials_are_redacted_from_responses_and_diagnostics(self):
        response = {"id": TASK_ID, "message": f"Bearer {TOKEN}"}
        result = self.run_helper(
            "get",
            TASK_ID,
            environment={
                "ARK_API_KEY": TOKEN,
                "SEED3D_TEST_CURL_RESPONSE": json.dumps(response),
            },
        )
        self.assert_success(
            result, {"id": TASK_ID, "message": "Bearer [REDACTED]"}
        )
        result = self.run_helper(
            "get",
            TASK_ID,
            environment={
                "ARK_API_KEY": TOKEN,
                "SEED3D_TEST_CURL_EXIT": "22",
                "SEED3D_TEST_CURL_STDERR": f"Rejected Bearer {TOKEN}\n",
                "SEED3D_TEST_CURL_RESPONSE": json.dumps({"error": TOKEN}),
            },
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("[REDACTED]", result.stderr)

    def test_temporary_files_are_cleaned_after_success_and_failure(self):
        scenarios = [
            {},
            {"SEED3D_TEST_CURL_EXIT": "22", "SEED3D_TEST_HTTP_STATUS": "500"},
            {"SEED3D_TEST_CURL_RESPONSE": "invalid JSON"},
            {"SEED3D_TEST_CURL_RESPONSE": '{"error":{"message":"failure"}}'},
        ]
        for scenario in scenarios:
            with self.subTest(scenario=scenario):
                environment = {"ARK_API_KEY": TOKEN, **scenario}
                result = self.run_helper("submit", IMAGE_URL, environment=environment)
                if scenario:
                    self.assertNotEqual(result.returncode, 0)
                else:
                    self.assert_success(result)
                self.assertEqual(list(self.scratch.iterdir()), [])
                self.assert_request()


if __name__ == "__main__":
    unittest.main()
