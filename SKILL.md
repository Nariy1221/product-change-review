---
name: product-change-review
description: Review product changes from request through acceptance. Use when designing or changing a user workflow, fixing a business defect, or reviewing whether a proposed implementation solves the user's actual problem and preserves established behavior.
license: MIT
---

# Product change review

## Before changing anything

Find the actor, the situation that prompted the request, and the outcome they need. Separate the reported problem, a suggested solution, and an illustrative example. Respect explicit product decisions. Check the order of delivery too: which change would make the next iteration cheaper or the next step possible? Proceed when the goal is clear. Ask only if a material business choice remains unresolved after checking the available evidence.

Trace one real path from the user's action to its visible and persisted effects. Open the relevant implementation and the closest accepted baseline (a decision, component, fixture, prototype, or prior release). Mark what must change, what must survive, and what lies outside the request. An accepted screen can remain intact when its backing rule changes. A demonstrated defect in an accepted design is grounds for a focused correction.

Find the assumption that makes the failure possible. For each decision, identify who knows the answer and when. Use trustworthy system evidence for identity and derived facts. Leave intent and consequential authorization with the person entitled to decide. Surface missing evidence only on the path that needs it. Guessing a match and asking every user to classify a record can both be wrong.

When business behavior changes, identify the confirmed rule it must preserve, including calculation grain or access scope when relevant. For lifecycle changes, follow identity, ownership, business status and technical credentials separately. At what event does the fact become true? What evidence exists *before* that event? Check for circular prerequisites, partial writes, interruption, retries, duplicate requests and pre-change records. Use the project's actual rules to decide which cases matter.

Before choosing the patch, fix a discriminating acceptance example: given the real failing starting state, when someone uses the normal entry point, what must happen and what must never be written, exposed, counted or requested? Anchor the expectation in the goal or an accepted rule. Keep missing legacy information missing when constructing the fixture.

## During implementation

Try removing the mistaken dependency, merging paths, reusing a working capability, or moving an existing decision to the event where evidence becomes available. Add a concept, field, endpoint, control or manual step only when you can name the unmet need it serves. Compare the total cost to users and maintainers, including failure recovery. A smaller diff that leaves two competing workflows can cost more.

Fix the producer of an invalid fact. Trace any already-persisted damage separately. Check direct consumers and preserve their legitimate behavior. Keep development instructions and the history of the correction out of user-facing content unless the reader needs them to act.

## Before delivery

Run the acceptance example through the original entry point. Compare before and after where possible. Inspect the resulting records as well as the screen or response. Exercise a negative case when it can expose a plausible failure. A hidden row can still affect a total, a credential can exist before a connection works, and a screenshot can look right while the operator still has to make an unnecessary choice.

Read the actual diff and walk the resulting user path as someone deciding whether to accept it. What grounded reason would they have to reject it? Check the original outcome, an avoidable step, a simpler complete fix, and any accepted behavior touched by the diff. Correct a concrete finding and rerun the check it affects. Report the evidence at its actual level (simulation, API, running product, user experience), plus any material gap.

Scale review to each change in a mixed request. For a local label or style change, a quick scope comparison and a direct check can finish the job. Keep the reasoning internal unless a decision or gap matters to the user. For identity, permissions, cross-module state, irreversible facts or repeated failed fixes, inspect the relevant lifecycle and seek an independent review when available. Otherwise take a fresh self-review pass from the original facts. Stop when the affected path and preservation claims have adequate evidence.

Consult [worked cases](references/review-cases.md) when the right decision depends on timing or ownership. Use [failure patterns](references/failure-patterns.md) when a plausible fix or passing test leaves the original complaint unexplained.
