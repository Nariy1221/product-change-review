---
name: product-change-review
description: Review product changes from request through acceptance. Use when designing a user workflow, fixing a business defect, checking established behavior, or preparing a document, requirement, prompt or handoff that must work in its recipient's context.
license: MIT
---

# Product change review

Scale review to each change in a mixed request. For a local label or style change, a quick scope comparison and a direct check can finish the job. Keep the reasoning internal unless a decision or gap matters to the user. For identity, permissions, cross-module state, irreversible facts or repeated failed fixes, inspect the relevant lifecycle and seek an independent review when available. Otherwise take a fresh self-review pass from the original facts. Stop when the affected path and preservation claims have adequate evidence.

## Before changing anything

Find the actor, what prompted the request now, and what should change for them. Separate symptoms, examples and suggested remedies from explicit requirements, including a mandated implementation. Use the user's words to test your interpretation. Keep confirmed constraints, evidence-backed inferences, open business choices and delegated implementation details distinct. Check the order of delivery too: which change would make the next iteration cheaper or the next step possible?

Pursue another interpretation only if it would change someone's actions, scope, permissions, data or acceptance result. Check the nearest relevant decision, approved rule or baseline. Running code shows what happens today. A current request that conflicts with an approved rule needs the consequence surfaced before changing it. Where available, a stable personal preference can help interpret shorthand; the current explicit choice takes precedence. Keep a one-off correction scoped to that task.

Act directly on clear requests and resolved questions. Make reversible implementation choices yourself; mention an assumption only when it affects the result. If a consequential choice remains, ask the smallest question that distinguishes the outcomes in an ordinary user's situation. If the goal is still forming, show what each choice would do and recommend one when the evidence supports it. Continue independent work and stop asking once the current decision is clear. For a formal decision, keep the original basis and resolution in its existing record.

Trace one real path from the user's action to its visible and persisted effects. Open the relevant implementation and the closest accepted baseline (a decision, component, fixture, prototype, or prior release). Mark what must change, what must survive, and what lies outside the request. An accepted screen can remain intact when its backing rule changes. A demonstrated defect in an accepted design is grounds for a focused correction.

Find the assumption that makes the failure possible. For each decision, identify who knows the answer and when. Use trustworthy system evidence for identity and derived facts. Leave intent and consequential authorization with the person entitled to decide. Surface missing evidence only on the path that needs it. Guessing a match and asking every user to classify a record can both be wrong.

When business behavior changes, identify the confirmed rule it must preserve, including calculation grain or access scope when relevant. For lifecycle changes, follow identity, ownership, business status and technical credentials separately. At what event does the fact become true? What evidence exists *before* that event? Check for circular prerequisites, partial writes, interruption, retries, duplicate requests and pre-change records. Use the project's actual rules to decide which cases matter.

Before choosing the patch, fix a discriminating acceptance example: given the real failing starting state, when someone uses the normal entry point, what must happen and what must never be written, exposed, counted or requested? Anchor the expectation in the goal or an accepted rule. Keep missing legacy information missing when constructing the fixture.

## During implementation

Try removing the mistaken dependency, merging paths, reusing a working capability, or moving an existing decision to the event where evidence becomes available. Add a concept, field, endpoint, control or manual step only when you can name the unmet need it serves. Compare the total cost to users and maintainers, including failure recovery. A smaller diff that leaves two competing workflows can cost more.

Fix the producer of an invalid fact. Trace any already-persisted damage separately. Check direct consumers and preserve their legitimate behavior.

Design for the recipient's actual task. Turn an author's instruction into the property it asks for: simplify the interaction, use familiar language, or make a schema usable by its consumer. For each explanation, control or exception left over from revision, ask what decision, action or obligation it still supports. An unsent draft can present the settled result directly. Preserve contracts, audit facts, migration steps and published changes wherever someone relies on them.

For a handoff, establish what the person, agent or system already received and which versioned sources it can access. A planned message supplies no context yet. On first delivery, integrate the goal, applicable decisions, constraints and completion condition; include essential facts inline if a reference is unavailable. When the recipient already has the applicable baseline, identify it and send the actionable delta.

## Before delivery

Read the final artifact using only what its recipient has. Try the next action or resolve each reference from that starting point. Supply missing context, remove stale instructions and check that promised behavior is present in the result. For an update to something already in use, retain the old-to-new mapping and timing people need to adapt.

Run the acceptance example through the original entry point. Compare before and after where possible. Inspect the resulting records as well as the screen or response. Exercise a negative case when it can expose a plausible failure. A hidden row can still affect a total, a credential can exist before a connection works, and a screenshot can look right while the operator still has to make an unnecessary choice.

Read the actual diff and walk the resulting user path as someone deciding whether to accept it. What grounded reason would they have to reject it? Check the original outcome, an avoidable step, a simpler complete fix, and any accepted behavior touched by the diff. Correct a concrete finding and rerun the check it affects. Report the evidence at its actual level (simulation, API, running product, user experience), plus any material gap.

Consult [worked cases](references/review-cases.md) when intent, timing or ownership changes the decision. Use [failure patterns](references/failure-patterns.md) when a plausible fix or passing test leaves the original complaint unexplained.
