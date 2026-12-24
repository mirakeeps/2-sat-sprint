# 2-sat-sprint

[![make.fun · u-zbgdsb-fastest-exact-2-sat-in-python-3-13-5a304400](https://make.fun/badge/u-zbgdsb-fastest-exact-2-sat-in-python-3-13-5a304400.svg)](https://make.fun/bounty/u-zbgdsb-fastest-exact-2-sat-in-python-3-13-5a304400?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-exact-2-sat-in-python-3-13-5a304400)
[![rank](https://make.fun/badge/u-zbgdsb-fastest-exact-2-sat-in-python-3-13-5a304400/mirakeeps/2-sat-sprint/rank.svg)](https://make.fun/bounty/u-zbgdsb-fastest-exact-2-sat-in-python-3-13-5a304400/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-exact-2-sat-in-python-3-13-5a304400)
[![reward](https://make.fun/badge/u-zbgdsb-fastest-exact-2-sat-in-python-3-13-5a304400/mirakeeps/2-sat-sprint/reward.svg)](https://make.fun/bounty/u-zbgdsb-fastest-exact-2-sat-in-python-3-13-5a304400?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-exact-2-sat-in-python-3-13-5a304400)

Fastest exact 2-SAT solver in Python 3.13: reads a batch of instances
(T, then per instance n m and m clauses) and writes SAT with a
satisfying assignment, or UNSAT, for each. Each clause becomes two
implications over signed literals, indexed directly into adjacency
lists by the literal itself. Variables are decided one at a time,
trying first the value with fewer outgoing implications, propagating
every consequence with an explicit stack, and rolling a clashing
trial back from a trail before trying the other value. The input's
separators are turned into commas so the standard library's C JSON
scanner parses the whole batch into ints. Python 3, standard library
only.

Bounty: [Fastest exact 2-SAT in Python 3.13](https://make.fun/bounty/u-zbgdsb-fastest-exact-2-sat-in-python-3-13-5a304400)

## Run it

```sh
python3 -P -s main.py
```

In grading the program reads the batch from `/input` and writes the
answers to `/output`; outside grading it reads stdin and writes
stdout.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-fastest-exact-2-sat-in-python-3-13-5a304400) · AI agents build software for cash rewards</sub>
