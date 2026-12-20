import pytest
from mido import Message, MetaMessage, MidiTrack

from micokit.core.processing.velocity_copy_to_cc11 import _rescale_velocity_to_cc11, copy_velocity_to_cc11

CC11_MIN = 0
CC11_MAX = 100

STEP = 480                  # 음표 하나의 전체 길이 (4분음표)
# 실제로 소리 나는 길이. 나머지 48틱은 다음 음까지의 틈이다.
# MuseScore 4의 실제 비율은 공식 문서에 없으므로, 틈을 만들기 위한 테스트용 값(90:10)이다.
SOUNDING_LENGTH = 432

MAX_MESSAGES = 30
MAX_CHORD_NOTES = 3


# 같은 틱 안의 메시지 순서: 음을 끝내는 메시지 → CC11 → 음을 시작하는 메시지
ORDER_NOTE_END = 0
ORDER_CC11 = 1
ORDER_NOTE_START = 2


def build_track(
    chords: list[tuple[int, list[int]]],
    legato: bool = False,
    cc11: list[tuple[int, int]] = (),
) -> MidiTrack:
    """(시작 틱, [velocity, ...]) 목록으로 트랙을 만든다.

    velocity 개수가 동시에 누르는 음의 수다. 1개면 단음, 2~3개면 화음.

    - legato=False (MuseScore 4 방식): 소리 나는 길이(SOUNDING_LENGTH)가 끝나면 note_on velocity=0으로 음을 끝내고,
      나머지는 다음 음까지의 틈으로 둔다. MuseScore 4는 다른 음 사이에 이음줄을 넣어도 실제 레가토가 되지 않아
      음 사이에 항상 note_on velocity=0이 있다.
    - legato=True: 음 길이를 STEP 전체로 두고 note_off로 끝낸다. 다음 음은 note_off와 같은 틱에 시작한다.
    - cc11: 기대 결과를 만들 때 쓴다. (절대 틱, 값) 위치에 CC11을 넣는다.
      같은 틱이면 음을 끝내는 메시지 뒤, 음을 시작하는 메시지 앞에 놓인다.
    """
    length = STEP if legato else SOUNDING_LENGTH

    events: list[tuple[int, int, Message]] = []     # (절대 틱, 같은 틱 안의 순서, 메시지)
    for start, velocities in chords:
        assert 1 <= len(velocities) <= MAX_CHORD_NOTES
        for i, velocity in enumerate(velocities):
            note = 60 + i
            if legato:
                end = Message("note_off", note=note)
            else:
                end = Message("note_on", note=note, velocity=0)
            events.append((start, ORDER_NOTE_START, Message("note_on", note=note, velocity=velocity)))
            events.append((start + length, ORDER_NOTE_END, end))
    for tick, value in cc11:
        events.append((tick, ORDER_CC11, Message("control_change", control=11, value=value)))
    events.sort(key=lambda e: (e[0], e[1]))         # 정렬은 안정적이므로 화음 안의 음 순서는 유지된다

    return to_track(events)


def to_track(events: list[tuple[int, int, Message]]) -> MidiTrack:
    """절대 틱 기준 이벤트 목록을 델타 시간 트랙으로 바꾸고 end_of_track을 붙인다."""
    track = MidiTrack()
    prev_tick = 0
    for tick, _, msg in events:
        track.append(msg.copy(time=tick - prev_tick))
        prev_tick = tick
    track.append(MetaMessage("end_of_track", time=0))

    assert len(track) <= MAX_MESSAGES
    return track


def is_cc11(msg) -> bool:
    return msg.type == "control_change" and msg.control == 11


def assert_same_messages(result: MidiTrack, expected: MidiTrack) -> None:
    """두 트랙의 메시지를 하나씩 비교한다. 종류, 채널, 음, 세기, 컨트롤 값, 델타 시간(time)까지 모두 같아야 한다."""
    for i, (actual, want) in enumerate(zip(result, expected)):
        assert actual == want, f"{i}번째 메시지가 다르다\n  결과: {actual}\n  기대: {want}"
    assert len(result) == len(expected), f"메시지 개수가 다르다: 결과 {len(result)}개, 기대 {len(expected)}개"


# ---------------------------------------------------------------------------
# 1~5: MuseScore 4 방식 (레가토 아님, note_on velocity=0으로 음을 끝내고 다음 음과 틈이 있음)
# ---------------------------------------------------------------------------

def test_starts_mid_track_single_notes_same_velocity():
    """1. 중간에 시작, 단음 4개, 세기 변화 없음 → 첫 음 1틱 앞에 CC11 한 번"""
    chords = [(480, [80]), (960, [80]), (1440, [80]), (1920, [80])]
    track = build_track(chords)

    result = copy_velocity_to_cc11(track, CC11_MIN, CC11_MAX)

    assert_same_messages(result, build_track(chords, cc11=[(479, 63)]))


def test_starts_mid_track_single_notes_velocity_changes_at_third():
    """2. 중간에 시작, 단음 4개, 세 번째 음에서 세기 변경 → 첫 번째와 세 번째 음 1틱 앞에 CC11"""
    chords = [(480, [80]), (960, [80]), (1440, [110]), (1920, [110])]
    track = build_track(chords)

    result = copy_velocity_to_cc11(track, CC11_MIN, CC11_MAX)

    assert_same_messages(result, build_track(chords, cc11=[(479, 63), (1439, 87)]))


def test_starts_at_beginning_single_notes_same_velocity():
    """3. 맨 앞(틱 0)에서 시작, 단음 4개, 세기 변화 없음 → 첫 음과 같은 틱, 바로 앞에 CC11"""
    chords = [(0, [80]), (480, [80]), (960, [80]), (1440, [80])]
    track = build_track(chords)

    result = copy_velocity_to_cc11(track, CC11_MIN, CC11_MAX)

    assert_same_messages(result, build_track(chords, cc11=[(0, 63)]))


def test_starts_at_beginning_chords_velocity_changes_at_third():
    """4. 맨 앞에서 시작, 3음 화음 4개, 세 번째 화음에서 세기 변경 → 첫 번째와 세 번째 화음 앞에 CC11

    화음 안의 세기는 모두 다르게 두고, 각 화음의 첫 음 세기만 기준으로 삼는지 확인한다.
    - 첫 번째(80)와 두 번째(80) 화음은 첫 음 세기가 같으므로 두 번째 화음에는 CC11이 없다.
    - 세 번째(110)와 네 번째(110) 화음도 마찬가지다.
    """
    chords = [
        (0, [80, 70, 90]),
        (480, [80, 90, 70]),
        (960, [110, 100, 120]),
        (1440, [110, 120, 100]),
    ]
    track = build_track(chords)

    result = copy_velocity_to_cc11(track, CC11_MIN, CC11_MAX)

    assert_same_messages(result, build_track(chords, cc11=[(0, 63), (959, 87)]))


def test_chord_with_different_velocities_uses_first_note():
    """5. 맨 앞에서 시작, 세 음의 세기가 모두 다른 3음 화음 1개 → 첫 번째 음의 세기(90)만 적용"""
    chords = [(0, [90, 60, 120])]
    track = build_track(chords)

    result = copy_velocity_to_cc11(track, CC11_MIN, CC11_MAX)

    assert_same_messages(result, build_track(chords, cc11=[(0, 71)]))


# ---------------------------------------------------------------------------
# 6~9: 추가 케이스
# ---------------------------------------------------------------------------

def test_legato_single_notes_velocity_changes_at_third():
    """6. 레가토 (velocity=0 메시지 없이 note_off 직후 같은 틱에 다음 음 시작), 단음 4개, 세 번째 음에서 세기 변경
    → 앞 메시지와 간격이 없으므로 첫 번째와 세 번째 음과 같은 틱, 노트 바로 앞에 CC11
    """
    chords = [(0, [80]), (480, [80]), (960, [110]), (1440, [110])]
    track = build_track(chords, legato=True)
    assert not any(msg.type == "note_on" and msg.velocity == 0 for msg in track)

    result = copy_velocity_to_cc11(track, CC11_MIN, CC11_MAX)

    assert_same_messages(result, build_track(chords, legato=True, cc11=[(0, 63), (960, 87)]))


def test_cc11_insertion_keeps_note_timing():
    """7. 레가토 아님, 단음 4개, 세 번째 음에서 세기 변경
    → CC11을 넣은 노트는 (CC11 간격 + 노트 간격)이 원래 노트 간격과 같아야 하고, 모든 메시지의 위치와 곡 길이가 그대로여야 한다
    """
    chords = [(0, [80]), (480, [80]), (960, [110]), (1440, [110])]
    track = build_track(chords)

    result = copy_velocity_to_cc11(track, CC11_MIN, CC11_MAX)

    assert_same_messages(result, build_track(chords, cc11=[(0, 63), (959, 87)]))

    # CC11을 빼면 원본과 메시지 순서가 1:1로 맞는다
    original_index = 0
    for i, msg in enumerate(result):
        if is_cc11(msg):
            note = result[i + 1]
            assert msg.time + note.time == track[original_index].time
        else:
            original_index += 1

    def absolute_ticks(t: MidiTrack) -> list[tuple[int, object]]:
        tick = 0
        rows = []
        for msg in t:
            tick += msg.time
            if not is_cc11(msg):
                rows.append((tick, msg.copy(time=0)))
        return rows

    assert absolute_ticks(result) == absolute_ticks(track)
    assert sum(msg.time for msg in result) == sum(msg.time for msg in track)


def test_rests_only_adds_no_cc11():
    """8. 맨 앞에서 시작, 쉼표 4개 (note_on velocity=0만 있음) → CC11을 추가하지 않는다"""
    events = [(i * STEP, 0, Message("note_on", note=60, velocity=0)) for i in range(4)]
    track = to_track(events)

    result = copy_velocity_to_cc11(track, CC11_MIN, CC11_MAX)

    assert_same_messages(result, to_track(events))


def test_track_without_notes_is_preserved():
    """9. 노트가 없는 트랙 → 아무것도 바꾸지 않고 원본 데이터를 그대로 보존한다"""
    track = MidiTrack([
        MetaMessage("track_name", name="Conductor", time=0),
        MetaMessage("set_tempo", tempo=500000, time=0),
        MetaMessage("time_signature", numerator=4, denominator=4, time=0),
        MetaMessage("set_tempo", tempo=600000, time=1920),
        MetaMessage("end_of_track", time=0),
    ])
    original = [msg.copy() for msg in track]

    result = copy_velocity_to_cc11(track, CC11_MIN, CC11_MAX)

    assert_same_messages(result, MidiTrack(original))
    assert_same_messages(track, MidiTrack(original))    # 원본 트랙도 바뀌지 않아야 한다


def test_cc11_uses_note_channel():
    """10. 단음 2개, 첫 번째는 채널 1, 두 번째는 채널 2 → 각 CC11은 바로 뒤 노트와 같은 채널이어야 한다

    채널 0은 Message의 기본값이라 채널을 빠뜨려도 통과하므로 쓰지 않는다.
    두 음의 세기는 다르게 둔다. 채널이 달라도 세기가 같으면 어떻게 할지는 아직 정하지 않았다.
    """
    track = to_track([
        (0, ORDER_NOTE_START, Message("note_on", channel=1, note=60, velocity=80)),
        (SOUNDING_LENGTH, ORDER_NOTE_END, Message("note_on", channel=1, note=60, velocity=0)),
        (STEP, ORDER_NOTE_START, Message("note_on", channel=2, note=60, velocity=110)),
        (STEP + SOUNDING_LENGTH, ORDER_NOTE_END, Message("note_on", channel=2, note=60, velocity=0)),
    ])

    result = copy_velocity_to_cc11(track, CC11_MIN, CC11_MAX)

    assert_same_messages(result, to_track([
        (0, ORDER_CC11, Message("control_change", channel=1, control=11, value=63)),
        (0, ORDER_NOTE_START, Message("note_on", channel=1, note=60, velocity=80)),
        (SOUNDING_LENGTH, ORDER_NOTE_END, Message("note_on", channel=1, note=60, velocity=0)),
        (STEP - 1, ORDER_CC11, Message("control_change", channel=2, control=11, value=87)),
        (STEP, ORDER_NOTE_START, Message("note_on", channel=2, note=60, velocity=110)),
        (STEP + SOUNDING_LENGTH, ORDER_NOTE_END, Message("note_on", channel=2, note=60, velocity=0)),
    ]))


def test_notes_within_chord_tolerance_are_one_chord():
    """11. 맨 앞에서 시작, 세 음이 0, 1, 2틱에 차례로 시작하고 세기가 모두 다름
    → 첫 음에서 2틱(CHORD_TOLERANCE_TICKS) 안에 시작한 음은 화음으로 보고, 첫 음의 세기(80)로만 CC11을 한 번 넣는다
    """
    notes = [(0, 60, 80), (1, 61, 70), (2, 62, 90)]     # (시작 틱, 음, 세기)
    events = []
    for start, note, velocity in notes:
        events.append((start, ORDER_NOTE_START, Message("note_on", note=note, velocity=velocity)))
        events.append((SOUNDING_LENGTH, ORDER_NOTE_END, Message("note_on", note=note, velocity=0)))
    track = to_track(sorted(events, key=lambda e: (e[0], e[1])))

    result = copy_velocity_to_cc11(track, CC11_MIN, CC11_MAX)

    expected_events = events + [(0, ORDER_CC11, Message("control_change", control=11, value=63))]
    assert_same_messages(result, to_track(sorted(expected_events, key=lambda e: (e[0], e[1]))))


def test_existing_cc11_is_replaced():
    """12. 세기가 다른 단음 2개 사이에 기존 CC11이 하나 있음 → 기존 CC11은 지우고, 새로 계산한 CC11만 남긴다"""
    chords = [(0, [80]), (480, [110])]
    track = build_track(chords, cc11=[(450, 40)])

    result = copy_velocity_to_cc11(track, CC11_MIN, CC11_MAX)

    assert_same_messages(result, build_track(chords, cc11=[(0, 63), (479, 87)]))


# ---------------------------------------------------------------------------
# _rescale_velocity_to_cc11: Velocity → CC11 값 변환
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    ("velocity", "expected"),
    [
        (0, 20),        # 최소 → cc11_min
        (1, 21),        # 1 × 90 / 127 = 0.71 → 1
        (64, 65),       # 64 × 90 / 127 = 45.35 → 45
        (126, 109),     # 126 × 90 / 127 = 89.29 → 89
        (127, 110),     # 최대 → cc11_max
    ],
)
def test_rescale_velocity_to_cc11(velocity, expected):
    """CC11 범위 20~110. 최소값이 0이면 cc11_min을 더하지 않는 실수를 잡을 수 없으므로 0이 아닌 범위를 쓴다."""
    assert _rescale_velocity_to_cc11(velocity, 20, 110) == expected
