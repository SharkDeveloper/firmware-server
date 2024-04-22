import subprocess

import click

from os import getenv

from dotenv import load_dotenv

load_dotenv()

REGISTRY_URL = getenv("REGISTRY_URL")
REGISTRY_ID = getenv("REGISTRY_ID")
IMAGE = getenv("IMAGE")
VERSION = getenv("VERSION")
HTTP_PROXY = getenv("HTTP_PROXY")


@click.command()
@click.option("--no-proxy", is_flag=True, help="Disable build under proxy")
def main(no_proxy: bool) -> None:
    tag = f"{REGISTRY_URL}/{REGISTRY_ID}/{IMAGE}:{VERSION}"
    build_cmd = [
        "docker",
        "build",
        "--target",
        "development",
        "-t",
        tag,
        "-f",
        "Dockerfile",
    ]
    if not no_proxy:
        build_cmd.extend(
            [
                "--build-arg",
                f"HTTP_PROXY={HTTP_PROXY}",
                "--build-arg",
                f"HTTPS_PROXY={HTTP_PROXY}",
            ],
        )
    subprocess.run([*build_cmd, "."])
    subprocess.run(["docker", "push", tag])


if __name__ == "__main__":
    main()
