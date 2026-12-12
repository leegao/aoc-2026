program = open("day11/input.txt").read().split("\n")

# IntervalSet with eager merge semantics for inputs where we have lots of contrived checks like
#  { acc: IntervalSet(lo=1829, hi=1829, intervals=1, length=1) }
# acc = acc + 1 if acc < 1829
#  { acc: IntervalSet(lo=1828, hi=1829, intervals=1, length=2) }
# where we just so happens to hit checks that merge cleanly with existing intervals (avoiding the 2^k blowup with an exact multiset)
class IntervalSet:
    def __init__(self, intervals):
        merged = []
        for lo, hi in sorted(intervals):
            if lo > hi:
                continue
            if merged and lo <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
            else:
                merged.append((lo, hi))
        self.intervals = merged

    def sub(self, rhs):
        return IntervalSet([(lo - rhs, hi - rhs) for lo, hi in self.intervals])

    def rsub(self, lhs):
        return IntervalSet([(lhs - hi, lhs - lo) for lo, hi in self.intervals])

    def filter(self, op, y, neg=False):
        if neg:
            op = ">=" if op == "<" else "<="
        match op:
            case "<":
                return IntervalSet([(lo, min(hi, y - 1)) for lo, hi in self.intervals])
            case "<=":
                return IntervalSet([(lo, min(hi, y)) for lo, hi in self.intervals])
            case ">":
                return IntervalSet([(max(lo, y + 1), hi) for lo, hi in self.intervals])
            case ">=":
                return IntervalSet([(max(lo, y), hi) for lo, hi in self.intervals])
            case _:
                raise Exception("")

    def __or__(self, other):
        return IntervalSet(self.intervals + other.intervals)

    def __len__(self):
        return sum(hi - lo + 1 for lo, hi in self.intervals)

    def __repr__(self):
        if not self.intervals:
            return "IntervalSet(lo=None, hi=None, intervals=[], length=0)"
        lo = self.intervals[0][0]
        hi = self.intervals[-1][1]
        return f"IntervalSet(lo={lo}, hi={hi}, intervals={len(self.intervals)}, length={len(self)})"


acc = IntervalSet([(2026, 2026)])

for line in program[::-1]:
    if not line:
        continue
    tokens = line.split()
    after = acc
    match tokens:
        case ['acc', '=', 'acc', '+', rhs]:
            acc = acc.sub(int(rhs))
        case ['acc', '=', lhs, '-', 'acc']:
            acc = acc.rsub(int(lhs))

        case ['acc', '=', 'acc', '+', rhs, 'if', 'acc', op, cond_var]:
            # two branches, true and false
            a = acc.sub(int(rhs)).filter(op, int(cond_var))
            b = acc.filter(op, int(cond_var), neg=True)
            acc = a | b
        case ['acc', '=', lhs, '-', 'acc', 'if', 'acc', op, cond_var]:
            a = acc.rsub(int(lhs)).filter(op, int(cond_var))
            b = acc.filter(op, int(cond_var), neg=True)
            acc = a | b
        case _:
            raise Exception(f"ERROR: UNHANDLED $expr: {tokens}")
    print(f"{line}: {after} -> {acc}")

print(f"Intervals: {len(acc.intervals)}")
print(f"Total preimages: {len(acc)}")
print(f"Range: [{acc.intervals[0][0]}, {acc.intervals[-1][1]}]")
