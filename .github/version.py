"""Compute one build identity for all CI jobs, including partial reruns."""
import os
import re
from pathlib import Path


def version(base, ref, run):
    if not re.fullmatch(r"(0|[1-9]\d*)(\.(0|[1-9]\d*)){2}", base):
        raise ValueError("VERSION.txt must contain MAJOR.MINOR.PATCH")
    if ref.startswith("refs/tags/"):
        tag = ref.removeprefix("refs/tags/v")
        if not re.fullmatch(re.escape(base) + r"(-rc\.[1-9]\d*)?", tag):
            raise ValueError(f"Expected v{base} or v{base}-rc.N")
        return tag
    pr = re.fullmatch(r"refs/pull/(\d+)/merge", ref)
    suffix = f"pr.{pr[1]}" if pr else "dev"
    return f"{base}-{suffix}.{run}"


if __name__ == "__main__":
    base = Path("VERSION.txt").read_text().strip()
    build = version(base, os.environ["GITHUB_REF"], os.environ["GITHUB_RUN_NUMBER"])
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        print(f"version={build}", file=output)
        print(f"base={base}", file=output)
        print(f"commit={os.environ['GITHUB_SHA'][:12]}", file=output)
