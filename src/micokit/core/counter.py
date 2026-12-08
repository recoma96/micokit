class Counter:
    """UI와 무관한 순수 로직. Qt 없이 테스트할 수 있다."""

    def __init__(self) -> None:
        self.value = 0

    def increment(self) -> int:
        self.value += 1
        return self.value

    def reset(self) -> None:
        self.value = 0
