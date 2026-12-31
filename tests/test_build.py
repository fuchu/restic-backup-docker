"""Build-time variable overrides (RESTIC_VERSION, IMAGE_PREFIX)."""

from __future__ import annotations

import os
import subprocess
import uuid

import docker
from conftest import LABELS, ROOT
from helpers import run_once

OTHER_VERSION = "0.17.3"


def test_build_args_override_restic_version(docker_client: docker.DockerClient):
    """RESTIC_VERSION and IMAGE_PREFIX select the restic client image"""
    tag = f"rbd-build-args:{uuid.uuid4().hex[:8]}"
    prefix = os.environ.get("IMAGE_PREFIX", "docker.io/")
    try:
        subprocess.run(
            [
                "docker",
                "build",
                "--quiet",
                "--build-arg",
                f"RESTIC_VERSION={OTHER_VERSION}",
                "--build-arg",
                f"IMAGE_PREFIX={prefix}",
                "-t",
                tag,
                str(ROOT),
            ],
            check=True,
        )
        out = run_once(
            docker_client, tag, entrypoint=["restic"], command=["version"], labels=LABELS
        )
        assert f"restic {OTHER_VERSION}" in out
    finally:
        subprocess.run(["docker", "rmi", "-f", tag], capture_output=True)
