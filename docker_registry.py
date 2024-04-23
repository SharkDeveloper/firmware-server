import subprocess
import tomllib

import click

from os import getenv

from dotenv import load_dotenv

load_dotenv()

REGISTRY_URL = getenv("REGISTRY_URL")
REGISTRY_ID = getenv("REGISTRY_ID")
IMAGE = getenv("IMAGE")
HTTP_PROXY = getenv("HTTP_PROXY")


def get_version() -> str:
    with open("pyproject.toml", "rb") as f:
        data = tomllib.load(f)
        return str(data["tool"]["poetry"]["version"])


VERSION = get_version()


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
