"""Build a reproducible static Explorer bundle for an exact Git revision.

The packaging metadata identifies build inputs and output bytes, not a
ratification, independent signature, or guarantee of the host's current state.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import urllib.parse
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ("index.html", "app.js", "snapshot.js", "style.css")
META = b'  <meta name="uagf-build-revision" content="'
REV = re.compile(r"[a-f0-9]{40}")


def package(revision, assets):
    if not REV.fullmatch(revision):
        raise ValueError("A full Git commit SHA is required")
    if set(assets) != set(ASSETS):
        raise ValueError("Unexpected asset inventory")
    static = dict(assets)
    html = static["index.html"]
    if META in html or html.count(b"</head>") != 1:
        raise ValueError("Expected an unpackaged index.html")
    # Content is served at stable filenames, but a fresh HTML response must not
    # load JavaScript or CSS from an older cached deployment.
    for asset in ("style.css", "snapshot.js", "app.js"):
        token = asset.encode("ascii") + b'"'
        if html.count(token) != 1:
            raise ValueError("Expected exactly one static asset reference: " + asset)
        html = html.replace(token, asset.encode("ascii") + b"?v=" + revision.encode("ascii") + b'"')
    static["index.html"] = html.replace(
        b"</head>", META + revision.encode("ascii") + b'">\n</head>'
    )
    snapshot = json.loads(static["snapshot.js"].decode("utf-8").split("const SNAPSHOT = ", 1)[1].strip().removesuffix(";"))
    metadata = {
        "application_build_revision": revision,
        "snapshot_revision": snapshot["revision"],
        "snapshot_manifest_sha256": snapshot["manifest_sha256"],
        "institutional_release": snapshot["institutional_release"],
        "assets_sha256": {name: hashlib.sha256(static[name]).hexdigest() for name in sorted(static)},
    }
    static["build-manifest.json"] = (json.dumps(metadata, sort_keys=True, indent=2) + "\n").encode()
    destination = io.BytesIO()
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_STORED) as archive:
        for name in sorted(static):
            item = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, static[name])
    return destination.getvalue()


def build(ref):
    revision = subprocess.check_output(
        ["git", "rev-parse", "--verify", ref + "^{commit}"], cwd=ROOT, text=True
    ).strip()
    assets = {
        name: subprocess.check_output(["git", "show", revision + ":explorer/" + name], cwd=ROOT)
        for name in ASSETS
    }
    return package(revision, assets)


def verify_url(bundle, base):
    """Compare deployed asset bytes to the reviewed static bundle, not page text."""
    if urllib.parse.urlsplit(base).scheme != "https":
        raise ValueError("Use the final hosted HTTPS URL")
    with zipfile.ZipFile(io.BytesIO(bundle), "r") as archive:
        metadata = json.loads(archive.read("build-manifest.json"))
        for name, expected in metadata["assets_sha256"].items():
            if hashlib.sha256(archive.read(name)).hexdigest() != expected:
                raise ValueError("Invalid bundle hash for " + name)
        mismatches = []
        for name in (*ASSETS, "build-manifest.json"):
            url = urllib.parse.urljoin(base.rstrip("/") + "/", name) + "?v=" + metadata["application_build_revision"]
            request = urllib.request.Request(url, headers={"Cache-Control": "no-cache"})
            with urllib.request.urlopen(request, timeout=30) as response:
                actual = response.read()
            expected = archive.read(name)
            equal = actual == expected
            print(name, "MATCH" if equal else "MISMATCH", "served SHA-256", hashlib.sha256(actual).hexdigest())
            if not equal:
                mismatches.append(name)
        if mismatches:
            raise ValueError("Hosted byte mismatch: " + ", ".join(mismatches))
    return metadata


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--ref", default="HEAD")
    cli.add_argument("--out", type=Path)
    cli.add_argument("--verify-url", help="Compare a reviewed bundle to a deployed web root")
    args = cli.parse_args()
    if not args.out and not args.verify_url:
        cli.error("Specify --out and/or --verify-url")
    bundle = build(args.ref)
    if args.out:
        with args.out.open("xb") as output:
            output.write(bundle)
        print("Bundle SHA-256:", hashlib.sha256(bundle).hexdigest())
    if args.verify_url:
        print(json.dumps(verify_url(bundle, args.verify_url), indent=2))


if __name__ == "__main__":
    main()
