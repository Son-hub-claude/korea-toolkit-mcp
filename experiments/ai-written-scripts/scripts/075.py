# packages: hypothesis
# task: property-based tests
from hypothesis import assume, example, given, settings, strategies as st
from hypothesis.stateful import RuleBasedStateMachine, invariant, rule


def run_length_encode(s):
    out = []
    for ch in s:
        if out and out[-1][0] == ch:
            out[-1][1] += 1
        else:
            out.append([ch, 1])
    return out


def decode(pairs):
    return "".join(c * n for c, n in pairs)


@settings(max_examples=200, deadline=None)
@given(st.text())
@example("aaaa")
def test_round_trip(s):
    assert decode(run_length_encode(s)) == s


@given(st.lists(st.integers(), min_size=1))
def test_sorting(xs):
    assume(len(set(xs)) > 0)
    result = sorted(xs)
    assert result[0] == min(xs) and result[-1] == max(xs)


class StackMachine(RuleBasedStateMachine):
    def __init__(self):
        super().__init__()
        self.stack = []

    @rule(x=st.integers())
    def push(self, x):
        self.stack.append(x)
        assert self.stack.pop() == x
        self.stack.append(x)

    @invariant()
    def length_ok(self):
        assert len(self.stack) >= 0


test_round_trip()
test_sorting()
StackMachine.TestCase().runTest()
print("all properties passed")
