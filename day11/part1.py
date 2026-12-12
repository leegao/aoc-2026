program = open("day11/input.txt").read().split("\n")
acc = 2026

def evaluate_condition(acc, cond_expr):
    match cond_expr:
        case []:
            return True
        case ['if', 'acc', op, cond_var]:
            return acc < int(cond_var) if op == '<' else acc > int(cond_var)

for line in program:
    if not line:
        continue
    tokens = line.split()
    before = acc
    match tokens:
        case ['acc', '=', 'acc', '+', rhs, *cond_expr]:
            if evaluate_condition(acc, cond_expr):
                acc += int(rhs)
        case ['acc', '=', lhs, '-', 'acc', *cond_expr]:
            if evaluate_condition(acc, cond_expr):
                acc = int(lhs) - acc
        case _:
            print(f"ERROR: UNHANDLED $expr: {tokens}")
    print(f"{line}: {before} -> {acc}")

print(acc)
