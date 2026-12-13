from pathlib import Path

import mido


ALLOWED_SUFFIXES = (".mid", ".midi")


def load_midi(path: Path) -> mido.MidiFile:
    if path.suffix.lower() not in ALLOWED_SUFFIXES:
        raise TypeError("미디 파일만 업로드 할 수 있어요.")
    if not path.is_file():
        raise FileNotFoundError("파일을 찾을 수 없어요.")
    try:
        return mido.MidiFile(path)
    except (OSError, EOFError, ValueError, KeyError, IndexError):
        raise RuntimeError(f"MIDI 파일을 읽을 수 없습니다: {path.name}")
