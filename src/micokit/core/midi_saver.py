import os
from pathlib import Path

import mido


def save_midi(midi: mido.MidiFile, path: Path) -> None:
    """미디 파일을 path에 저장한다. 같은 경로에 파일이 있으면 덮어쓴다.

    같은 폴더의 임시 파일에 먼저 다 쓴 뒤 원래 파일과 바꿔치기한다.
    쓰는 도중에 실패해도 원래 파일은 그대로 남는다.
    """
    temp_path = path.with_name(f".{path.name}.tmp")
    try:
        midi.save(temp_path)
        os.replace(temp_path, path)
    except (OSError, ValueError) as e:
        temp_path.unlink(missing_ok=True)
        raise RuntimeError(f"MIDI 파일을 저장할 수 없습니다: {path.name}\n{e}") from e
