#!/usr/bin/env python3
"""Entry point for the make.fun news-image bounty (news-image-20261125).

This file is intentionally stdlib-only: the grader image ships no
third-party packages, so only ``os`` and ``shutil`` are imported here.
The front page itself is rendered at build time by ``gen.py`` (which
uses Pillow) and committed to the repository as ``entry.png``.

At grade time this script simply copies that committed image into the
output directory requested by the grader (never beside this script,
because the grader runs with a read-only repository):

    MAKEFUN_OUTPUT_DIR  (default: ``out``)

The copy is verified byte-for-byte against the source before the
script reports success, so a truncated or failed copy can never
silently pass as a finished entry.
"""
import os
import shutil


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# Name of the finished front-page image inside this repository.
SOURCE_NAME = "entry.png"

# Fallback output directory when the grader does not set one.
DEFAULT_OUTPUT_DIR = "out"

# Environment variable the grader sets to point at the output dir.
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _script_dir():
    """Directory that holds this script (and therefore entry.png)."""
    return os.path.dirname(os.path.abspath(__file__))


def _source_path():
    """Absolute path of the committed front-page image."""
    return os.path.join(_script_dir(), SOURCE_NAME)


def _output_dir():
    """Output directory from the environment, or the default."""
    value = os.environ.get(OUTPUT_DIR_ENV, "")
    if value:
        return value
    return DEFAULT_OUTPUT_DIR


def _output_path():
    """Absolute path of the image inside the output directory."""
    return os.path.join(_output_dir(), SOURCE_NAME)


def _ensure_output_dir():
    """Create the output directory (and parents) when it is missing."""
    path = _output_dir()
    if not os.path.isdir(path):
        os.makedirs(path, exist_ok=True)
    return path


def _files_match(first, second):
    """True when two files have identical size and identical bytes."""
    if os.path.getsize(first) != os.path.getsize(second):
        return False
    with open(first, "rb") as left:
        with open(second, "rb") as right:
            while True:
                left_chunk = left.read(65536)
                right_chunk = right.read(65536)
                if left_chunk != right_chunk:
                    return False
                if not left_chunk:
                    return True

def main():
    """Copy entry.png into the grader output directory and verify it."""
    source = _source_path()
    if not os.path.isfile(source):
        raise SystemExit("missing source image: " + source)
    _ensure_output_dir()
    destination = _output_path()
    shutil.copyfile(source, destination)
    if not _files_match(source, destination):
        raise SystemExit("copy verification failed: " + destination)
    size = os.path.getsize(destination)
    print("wrote %s (%d bytes)" % (destination, size))
    return 0


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    raise SystemExit(main())
