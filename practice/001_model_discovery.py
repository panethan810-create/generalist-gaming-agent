"""Local model-discovery exercise (reconstructed from the learning session)."""

from pathlib import Path


def find_models(root, pattern):
    root = Path(root)
    result = [f for f in root.rglob(f"*.{pattern}")
              if "sample_submission" not in str(f)]
    return sorted(result)


def prepare_fixture(root):
    """Create empty placeholder files for practice, not actual model weights."""
    for name in (
        "qwen/config.json", "qwen/model.safetensors",
        "gemma/config.json", "gemma/model.safetensors",
        "sample_submission/config.json",
        "sample_submission/model.safetensors", "README.md",
    ):
        path = Path(root) / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch(exist_ok=True)


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as root:
        prepare_fixture(root)
        for extension, expected in (("safetensors", 2), ("json", 2), ("md", 1)):
            matches = find_models(root, extension)
            print(extension, [str(p.relative_to(root)) for p in matches])
            assert len(matches) == expected
