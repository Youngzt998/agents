---
name: proof-track
description: Track the progress of a formal proof as a percentage that only grows, from weights given to the sub-theorems a final theorem is split into and split again with them. Use in every proof assistant project (Lean, Rocq, Isabelle, or similar) when a final theorem is taken on, when a theorem is split into lemmas, when a lemma's proof is accepted or breaks, and when the user asks how far a proof is.
---

# Proof progress tracking

Every proof assistant project keeps one progress table, with one percentage
per final theorem.

**Weights.** The proof of a final theorem weighs 100%: 5% for the derivation
of the final theorem from its first-level sub-theorems, 2% for the build of
the whole development with every sub-theorem closed, 93% for the first-level
sub-theorems. Whoever splits a theorem gives each sub-theorem a relative
weight, an estimate of its share of the work, and the weight is shared in that
proportion. A sub-theorem that is split again keeps 15% of its weight for its
own derivation from the next level and passes the rest to the sub-theorems it
is split into, again by relative weights.

**Credit.** A weight is credited when the proof assistant accepts the proof it
stands for: the file compiles and the proof holds no `sorry` (Lean) and no
`Admitted` (Rocq). A split sub-theorem is credited its 15% when its derivation
from the next level compiles. Each credit is appended to a ledger and stays
there.

**Changes of the split.** A sub-theorem can turn out to be stated wrongly and
be replaced, and sub-theorems can be added or removed. The credited amounts
stay. The weights of the sub-theorems without a credit are rescaled so that
credited and uncredited weights sum to 100%. A credited sub-theorem whose
proof breaks later carries no weight while it is repaired. The percentage of a
final theorem therefore only grows.

**The table.** It has two parts: the percentage of every final theorem by
hour, and for each final theorem the tree of its sub-theorems with the weight,
the proved share and the state of each.

**Tool.** `~/.agents/skills/proof-track/proof_track.py` keeps the weights, the
ledger and the table. The table is `PROGRESS.md` in the tracking directory,
which is `proof-track/` under the project unless `--dir` names another. Each
event of the proof work has one command:

| Event | Command |
|---|---|
| A final theorem is taken on | `proof <name>` |
| A theorem is split | `add <id> --proof <name> --weight <w>` for a first-level sub-theorem, `add <id> --parent <id> --weight <w>` below it |
| The final theorem compiles from its first-level sub-theorems | `top <name>` |
| The proof of a sub-theorem compiles | `close <id>` |
| A closed proof no longer compiles | `reopen <id>` |
| A sub-theorem leaves the split | `retire <id>` |
| The whole development builds with every sub-theorem closed | `final <name>` |
| The user asks how far the proof is | `table` |

Author (2026-12-01): "还要做一个证明进度track表，对于每一个pass的proof，从顶层拆分的
子定理给一个权重，再拆分的子定理再拆分权重。以此得到一个单调增的证明工作进度表。"
(English: "also make a proof progress tracking table: for the proof of each
pass, give a weight to the sub-theorems split from the top level, and split
the weight again for a sub-theorem that is split again; this yields a table of
the progress of the proof work that increases monotonically").
Author (2026-12-01): "把这样的proof进度track方式，做成我的personal agent rule里的
一个skill，叫做 proof-track，对所有的proof assistant形式化验证项目专用" (English:
"make this way of tracking proof progress a skill in my personal agent rules,
called proof-track, for all formal verification projects in a proof
assistant").
