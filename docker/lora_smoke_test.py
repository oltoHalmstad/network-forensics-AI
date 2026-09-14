"""Dependency check for the optional LoRA extension; it does not download a model."""

from importlib import import_module


def main() -> None:
    packages = ("torch", "transformers", "datasets", "peft", "accelerate")
    versions = {name: import_module(name).__version__ for name in packages}
    print("Optional LoRA environment ready:", versions)
    print("Read docker/optional-lora-lab.md before downloading any model or dataset.")


if __name__ == "__main__":
    main()

