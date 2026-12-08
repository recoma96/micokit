from pathlib import Path


def copy_velocity_to_cc11(src: Path) -> Path:
    output = src.with_name(f"{src.stem}_cc11{src.suffix}")

    # TODO 알고리즘 구현

    return output
