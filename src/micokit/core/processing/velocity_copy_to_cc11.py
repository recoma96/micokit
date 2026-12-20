from mido import MidiTrack, Message



CHORD_TOLERANCE_TICKS = 2       # 화음 인정 tick 구간
CC11_LEAD_TICKS  = 1            # CC11을 노트보다 몇 틱 앞에 둘지. 0이면 같은 틱
VELOCITY_MAX = 127


def copy_velocity_to_cc11(track: MidiTrack, cc11_min: int, cc11_max: int) -> MidiTrack:
    """트랙의 노트 Velocity를 CC11로 복사한 새 트랙을 돌려준다. 원본 트랙은 수정하지 않는다.

    :param track: 원본 트랙
    :param cc11_min: CC11 최소값 (0 이상, cc11_max 미만)
    :param cc11_max: CC11 최대값 (127 이하, cc11_min 초과)
    """
    new_track = MidiTrack()
    last_note_on_tick: int | None = None
    current_tick = 0

    prev_chord_velocities: list[int] = []
    chord_velocities: list[int] = []

    carry_time = 0

    for msg in track:
        current_tick += msg.time

        if carry_time:
            # 삭제된 cc11의 time를 다음 msg에 추가하기
            msg = msg.copy(time=msg.time + carry_time)
            carry_time = 0

        if msg.type == "note_on" and msg.velocity > 0:
            """
            msg_type == 'note_on'           msg가 노트(정확히는 음표또는 쉼표) 인지
            msg.velocity > 0                쉼표 같은 세기가 0이 아닌지, 즉 끝마치는 음이 아닌 시작하는 음인지
            """

            # cc11 을 추가하기 위한 재료
            cc11_value = _rescale_velocity_to_cc11(msg.velocity, cc11_min, cc11_max)

            # 이전 노트와 현재 노트를 비교했을 때 화음인지 -> 화음일 경우 cc11를 추가하지 않는다.
            is_chord_tone = (
                last_note_on_tick is not None
                and current_tick - last_note_on_tick <= CHORD_TOLERANCE_TICKS
            )
            if is_chord_tone:
                chord_velocities.append(msg.velocity)
                new_track.append(msg)
            else:
                prev_chord_velocities, chord_velocities = chord_velocities, [msg.velocity]
                last_note_on_tick = current_tick

                if len(prev_chord_velocities) == 0 or msg.velocity != prev_chord_velocities[0]:
                    _add_c11_in_track(new_track, msg, cc11_value)
                else:
                    new_track.append(msg)
        elif msg.type == "control_change" and msg.control == 11:
            carry_time += msg.time
        else:
            new_track.append(msg)

    return new_track

def _add_c11_in_track(track: MidiTrack, msg: Message, cc11_value: int):
    lead = min(CC11_LEAD_TICKS, msg.time)
    track.append(Message(
        "control_change",
        channel=msg.channel,
        control=11,
        value=cc11_value,
        time=msg.time - lead
    ))
    track.append(msg.copy(time=lead))


def _rescale_velocity_to_cc11(velocity: int, cc11_min: int, cc11_max: int) -> int:
    """Velocity(0~127)를 CC11 범위(cc11_min~cc11_max)로 선형 변환한다.

    0 → cc11_min, 127 → cc11_max이고, 그 사이는 비율을 유지해 가장 가까운 정수로 반올림한다.
    예) 범위 20~110: 0 → 20, 64 → 65, 127 → 110
    """
    ratio = velocity / VELOCITY_MAX
    # 분모 127이 홀수라 x.5가 나올 수 없으므로 round()의 짝수 반올림 문제가 생기지 않는다.
    return cc11_min + round(ratio * (cc11_max - cc11_min))
