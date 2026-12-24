"""Fastest exact 2-SAT solver.

Each clause (a or b) is two implications, not-a -> b and not-b -> a,
stored as adjacency lists over the 2n literals.  Literals keep their
signed form: a list of length 2n+1 is indexed by the literal itself,
Python's negative indexing wraps -n..-1 to the tail, and negation is
just -lit, so building the graph needs no offset arithmetic or sign
branch.  Variables are decided one at a time, trying first the value
whose literal has fewer outgoing implications: every implication that
follows is propagated with an explicit stack, and if a variable is
forced both ways the trial is rolled back from a trail and the other
value is tried; a clash on both values means UNSAT.  Every successful
assignment is made once, so the work is linear in the size of the
implication graph apart from failed trials, which the rollback undoes
exactly.

The input is plain decimal integers separated by single spaces and
newlines, so turning those separators into commas makes it a JSON
array, and the standard library's C JSON scanner turns it into a list
of ints about twice as fast as splitting and converting each token.

Reads /input/<id>.in and writes /output/<id>.out in grading; falls
back to stdin/stdout when /input holds no file.
"""

import os
import sys
from _json import make_scanner


class _ScanContext:
    # The attributes the C JSON scanner reads from its context; this is
    # json.JSONDecoder's setup reduced to what an array of ints needs.
    object_hook = None
    parse_int = int
    parse_float = float
    parse_constant = None
    strict = True
    object_pairs_hook = None
    memo = {}


_scan = make_scanner(_ScanContext())
_SEPARATORS = bytes.maketrans(b" \n", b",,")


def solve(data):
    if not data.strip():
        return b""
    _ScanContext.memo.clear()
    ints = _scan(
        (b"[" + data.translate(_SEPARATORS).rstrip(b",") + b"]").decode("ascii"),
        0,
    )[0]
    out = []
    pos = 1
    for _ in range(ints[0]):
        n = ints[pos]
        m = ints[pos + 1]
        pos += 2
        adj = [[] for _ in bytes(2 * n + 1)]
        clauses = iter(ints[pos:pos + 2 * m])
        pos += 2 * m
        for a in clauses:
            b = next(clauses)
            adj[-a].append(b)
            adj[-b].append(a)

        # state[lit] is 1 when that literal is true, else 0; negative
        # literals index from the tail.  Deciding every variable
        # (directly or by propagation) assigns each variable exactly
        # one of its two literals when the instance is SAT, so the
        # positive half of state is the assignment.
        state = bytearray(2 * n + 1)
        trail = []
        unsat = False
        for var in range(1, n + 1):
            if state[var] or state[-var]:
                continue
            if len(adj[var]) <= len(adj[-var]):
                trials = (var, -var)
            else:
                trials = (-var, var)
            decided = False
            for lit in trials:
                mark = len(trail)
                stack = [lit]
                clash = False
                while stack:
                    cur = stack.pop()
                    if state[cur]:
                        continue
                    if state[-cur]:
                        clash = True
                        break
                    state[cur] = 1
                    trail.append(cur)
                    stack.extend(adj[cur])
                if not clash:
                    decided = True
                    break
                for done in trail[mark:]:
                    state[done] = 0
                del trail[mark:]
            if not decided:
                unsat = True
                break
            if len(trail) == n:
                break
        if unsat:
            out.append(b"UNSAT\n")
        else:
            vals = bytes(state[1:n + 1]).translate(_DIGITS)
            spaced = bytearray(b"0 " * n)
            spaced[0::2] = vals
            out.append(b"SAT\n" + bytes(spaced) + b"\n")
    return b"".join(out)


_DIGITS = bytes.maketrans(b"\x00\x01", b"01")


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            with open(os.path.join("/input", name), "rb") as fh:
                data = fh.read()
            answer = solve(data)
            with open(os.path.join("/output", name[:-3] + ".out"), "wb") as fh:
                fh.write(answer)
            return
    sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
