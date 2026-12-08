from micokit.core.counter import Counter


def test_increment():
    counter = Counter()
    assert counter.increment() == 1
    assert counter.increment() == 2


def test_reset():
    counter = Counter()
    counter.increment()
    counter.reset()
    assert counter.value == 0
