# Receiver balance: bounded autoresearch pilot

Borrow the separation of implementation and evaluation from
[autoresearch](https://github.com/karpathy/autoresearch/blob/master/program.md),
not its open-ended loop. This program authorizes no daemon, dependency
installation, physics change, destructive reset or scientific experiment.

- Variable: only the time quadrature in `receiver_flux_quadrature.py`.
  The first pilot compares a fixed registry: trapezoid, cumulative Simpson,
  integrated PCHIP and integrated cubic spline, once each in that order.
- Fixed: the evaluator, input generator, signs, contrast, controls, decision
  windows, tolerances and budget in the [pilot protocol](../../../reports/project/meta/preregistration/receiver_balance_autoresearch_pilot_2026-12-15.md).
  A broken balance or failed injected-error control cannot be bought off
  with a smaller score elsewhere. Do not repair and retry inside this pilot.
- Keep all development outcomes. Select exactly one eligible method by
  smallest worst error in the even excess, then smallest worst raw
  balance error, then the registered order. Publish the choice
  before running the holdout. The held-back instances are generated once
  after selection; their generator is public, their draw is not used for
  selection. Do not try another method on that draw if the winner fails.
- Stop after at most four development evaluations and one holdout.
  The protocol applies only to the constructed fixtures. It does not open
  an experiment or change a claim at the physics gate.
