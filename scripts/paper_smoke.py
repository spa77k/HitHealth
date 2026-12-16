#!/usr/bin/env python3
"""Run integration tests for a Paper plugin on a throwaway Paper server.

Standard library only (Python 3.10+).

Paper server JARs and dependency plugins are read from the folder named by
PAPER_SERVER_DATA, or from server-data/ at the repository root. A missing
``paper-<version>-<build>.jar`` is downloaded from PaperMC and checked against
its published SHA-256 (set PAPER_NO_DOWNLOAD=1 to disable).

prepare() runs Paper's one-time setup (downloading the Minecraft server and
libraries) on its own, before the test server starts, and keeps the result in
server-data. Test timeouts therefore cover only the test run.

Starting a server writes ``eula=true``: by using this module you accept the
Minecraft EULA (https://aka.ms/MinecraftEULA).
"""
from pathlib import Path
import hashlib
import json
import os
import re
import shutil
import subprocess
import threading
import time
import urllib.request
import zipfile

__version__ = "1.0.0"

# Folders Paper's setup creates. Kept in server-data so later runs skip the download.
RUNTIME_DIRS = ("libraries", "cache", "versions")
PAPER_JAR_NAME = re.compile(r"paper-(?P<version>[0-9][0-9A-Za-z.\-]*?)-(?P<build>\d+)\.jar")
FILL_API = "https://fill.papermc.io/v3/projects/paper/versions/{version}/builds/{build}"
USER_AGENT = f"hithealth-paper-smoke/{__version__} (+https://github.com/spa77k/HitHealth)"


def find_java():
    """JAVA_BIN, then JAVA_HOME/bin/java, then Homebrew's OpenJDK, then java on PATH."""
    if os.environ.get("JAVA_BIN"):
        return os.environ["JAVA_BIN"]
    if os.environ.get("JAVA_HOME"):
        return str(Path(os.environ["JAVA_HOME"]) / "bin/java")
    homebrew = Path("/opt/homebrew/opt/openjdk/bin/java")
    if homebrew.exists():
        return str(homebrew)
    return "java"


def fail(message):
    """Print ``FAILED: message`` and exit with status 1."""
    print("FAILED: " + message, flush=True)
    raise SystemExit(1)


def check(ok, message):
    """Fail with ``message`` unless ``ok`` is true."""
    if not ok:
        fail(message)


def print_matching(output, words, prefix=""):
    """Print only the lines that contain one of ``words``."""
    for line in output.splitlines():
        if any(word in line for word in words):
            print(prefix + line.rstrip(), flush=True)


def _fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def download_paper(jar_name, destination):
    """Download ``paper-<version>-<build>.jar`` from PaperMC into ``destination``.

    Returns the path, or None when the name does not follow that pattern.
    """
    match = PAPER_JAR_NAME.fullmatch(jar_name)
    if not match:
        return None
    build = json.loads(_fetch(FILL_API.format(**match.groupdict())))
    download = build["downloads"]["server:default"]
    data = _fetch(download["url"])
    if hashlib.sha256(data).hexdigest() != download["checksums"]["sha256"]:
        fail(f"SHA-256 mismatch for downloaded {jar_name}")
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=True)
    path = destination / jar_name
    temporary = path.with_suffix(".part")
    temporary.write_bytes(data)
    temporary.replace(path)
    return path


class PaperTest:
    """Prepare and run one isolated Paper server for a plugin."""

    def __init__(self, root, name, paper_jar, *, port=25565, properties=(),
                 server_data=None, env=None):
        self.root = Path(root)
        self.name = name
        self.work = self.root / "target" / f"{name}-paper-smoke"
        self.plugins = self.work / "plugins"
        self.paper_jar = paper_jar
        self.port = str(port)
        # "key=value" entries that override the defaults below.
        self.properties = list(properties)
        self.source = (Path(server_data) if server_data
                       else Path(os.environ.get("PAPER_SERVER_DATA", Path(__file__).resolve().parents[1] / "server-data")))
        self.java = find_java()
        self.env = env

    def prepare(self):
        """Recreate the work folder with paper.jar, eula.txt and server.properties."""
        if self.work.exists():
            shutil.rmtree(self.work)
        self.plugins.mkdir(parents=True)
        for name in RUNTIME_DIRS:
            generated = self.source / name
            if generated.exists():
                shutil.copytree(generated, self.work / name)
        paper = self.source / self.paper_jar
        if not paper.exists() and not os.environ.get("PAPER_NO_DOWNLOAD"):
            print(f"Downloading {self.paper_jar} from PaperMC into {self.source}", flush=True)
            paper = download_paper(self.paper_jar, self.source) or paper
        if not paper.exists():
            fail(f"Paper server JAR not found: {paper} "
                 "(set PAPER_SERVER_DATA to the folder that holds it)")
        shutil.copy2(paper, self.work / "paper.jar")
        self._set_up_paper()
        (self.work / "eula.txt").write_text("eula=true\n", encoding="utf-8")
        self._write_properties()
        return self

    def _set_up_paper(self, timeout=900):
        """Run Paper's setup without starting the server, then keep its output in server-data."""
        try:
            result = subprocess.run(
                [self.java, "-Dpaperclip.patchonly=true", "-jar", "paper.jar"],
                cwd=self.work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, timeout=timeout, env=self.env,
            )
        except subprocess.TimeoutExpired:
            fail(f"Paper setup did not finish within {timeout} seconds")
        if result.returncode != 0:
            print(result.stdout, flush=True)
            fail(f"Paper setup failed (exit code {result.returncode})")
        for name in RUNTIME_DIRS:
            generated = self.work / name
            if not generated.exists():
                continue
            for path in generated.rglob("*"):
                target = self.source / name / path.relative_to(generated)
                if path.is_file() and not target.exists():
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(path, target)

    def _write_properties(self):
        values = {
            "server-ip": "127.0.0.1",
            "server-port": self.port,
            "online-mode": "false",
            "level-type": "minecraft:flat",
            "spawn-protection": "0",
        }
        for item in self.properties:
            key, _, value = item.partition("=")
            values[key.strip()] = value
        text = "".join(f"{key}={value}\n" for key, value in values.items())
        (self.work / "server.properties").write_text(text, encoding="utf-8")

    def add_plugin(self, source, name=None):
        """Copy a built plugin JAR into plugins/."""
        source = Path(source)
        if not source.exists():
            fail(f"Plugin JAR not found: {source} (build it first)")
        shutil.copy2(source, self.plugins / (name or source.name))

    def add_dependency(self, name, target=None, required=True):
        """Copy a dependency JAR from server-data/plugins into plugins/.

        Returns False when an optional dependency is missing.
        """
        source = self.source / "plugins" / name
        if not source.exists():
            if required:
                fail(f"Dependency plugin not found: {source} "
                     "(put it in server-data/plugins or set PAPER_SERVER_DATA)")
            return False
        shutil.copy2(source, self.plugins / (target or name))
        return True

    def make_probe(self, jar_name, plugin_yml, class_dir, pattern):
        """Build a probe plugin from ``plugin_yml`` and classes in target/test-classes/class_dir."""
        classes = sorted((self.root / "target/test-classes" / class_dir).glob(pattern))
        with zipfile.ZipFile(self.plugins / jar_name, "w") as jar:
            jar.writestr("plugin.yml", plugin_yml)
            for source in classes:
                jar.write(source, class_dir + "/" + source.name)

    def write_config(self, relative_path, text):
        """Write a file under plugins/, creating parent folders."""
        path = self.plugins / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def _log(self, path):
        if not Path(path).exists():
            return ""
        return Path(path).read_text(encoding="utf-8", errors="replace")

    def run_until_marker(self, markers, *, timeout=240, stop_timeout=60,
                         jvm_args=(), words=()):
        """Read stdout until a line contains one of ``markers``, then wait for exit."""
        markers = tuple(markers)
        process = subprocess.Popen(
            [self.java, *jvm_args, "-jar", "paper.jar", "--nogui"],
            cwd=self.work, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True, bufsize=1, env=self.env,
        )
        lines = []
        done = threading.Event()

        def read_output():
            for line in process.stdout:
                lines.append(line)
                if any(marker in line for marker in markers):
                    done.set()

        reader = threading.Thread(target=read_output, daemon=True)
        reader.start()
        try:
            if not done.wait(timeout):
                fail(f"Paper did not report a result within {timeout} seconds")
            try:
                process.wait(stop_timeout)
            except subprocess.TimeoutExpired:
                pass
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
            reader.join(5)
            process.stdin.close()
            process.stdout.close()
        output = "".join(lines)
        print_matching(output, words)
        return output

    def run_to_exit(self, *, log_name="run.log", timeout=240, jvm_args=(),
                    words=(), label=None):
        """Log to a file and wait for the server to exit. Returns (returncode, output)."""
        log_path = self.work / log_name
        with log_path.open("w", encoding="utf-8") as log:
            result = subprocess.run(
                [self.java, *jvm_args, "-jar", "paper.jar", "--nogui"],
                cwd=self.work, stdout=log, stderr=subprocess.STDOUT,
                timeout=timeout, env=self.env,
            )
        output = self._log(log_path)
        print_matching(output, words, prefix=f"[{label}] " if label else "")
        return result.returncode, output

    def run_with_commands(self, commands, *, startup_marker="Done (",
                          startup_timeout=600, stop_timeout=120,
                          log_name="run.log", jvm_args=(), words=()):
        """Wait for startup, send console commands, then wait for exit.

        ``commands`` is a sequence of (seconds to wait before sending, command).
        End it with ``stop``.
        """
        log_path = self.work / log_name
        with log_path.open("w", encoding="utf-8") as log:
            process = subprocess.Popen(
                [self.java, *jvm_args, "-jar", "paper.jar", "--nogui"],
                cwd=self.work, stdin=subprocess.PIPE, stdout=log,
                stderr=subprocess.STDOUT, text=True, env=self.env,
            )

            deadline = time.time() + startup_timeout
            while time.time() < deadline:
                if startup_marker in self._log(log_path):
                    break
                if process.poll() is not None:
                    fail(f"Paper exited before startup (exit code {process.returncode}): {log_path}")
                time.sleep(0.5)
            else:
                process.kill()
                process.wait()
                fail(f"Paper did not finish starting within {startup_timeout} seconds: {log_path}")

            for delay, command in commands:
                time.sleep(delay)
                if process.poll() is not None:
                    fail(f"Paper has already exited; cannot send: {command}")
                process.stdin.write(command + "\n")
                process.stdin.flush()

            try:
                process.wait(timeout=stop_timeout)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
                fail(f"Paper did not exit within {stop_timeout} seconds after the last command")
            finally:
                process.stdin.close()

        output = self._log(log_path)
        print_matching(output, words)
        return output
