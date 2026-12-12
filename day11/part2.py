program = open("day11/input.txt").read().split("\n")


class Values(set):
    def sub(self, rhs):
        values = Values({x - rhs for x in self})
        return values

    def rsub(self, lhs):
        values = Values({lhs - x for x in self})
        return values


acc = Values({2026}) # and we pull back this time


def cond(op, x, y, neg=False):
    match op:
        case '<':
            return x < y if not neg else not (x < y)
        case '>':
            return x > y if not neg else not (x > y)
        case _:
            raise Exception("")

states = {}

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
            a = {x for x in acc.sub(int(rhs)) if cond(op, x, int(cond_var))}
            b = {x for x in acc if cond(op, x, int(cond_var), True)}
            acc = Values(a | b)
        case ['acc', '=', lhs, '-', 'acc', 'if', 'acc', op, cond_var]:
            a = {x for x in acc.rsub(int(lhs)) if cond(op, x, int(cond_var))}
            b = {x for x in acc if cond(op, x, int(cond_var), True)}
            acc = Values(a | b)
        case _:
            print(f"ERROR: UNHANDLED $expr: {tokens}")
    print(f"{line}: {after} -> {acc}")

print(acc)
print(len(acc))
