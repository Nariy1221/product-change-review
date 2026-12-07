# product-change-review

[简体中文](README.zh-CN.md)

A field technician asks for automatic updates because getting each new build onto a terminal requires another visit. An agent adds an update button inside the enrollment wizard. The download works, the signature checks pass, and the technician still has to visit every unenrolled terminal. Even a sound updater can arrive too late: shipping the rest of the wizard first means distributing each intermediate fix by hand.

This Agent Skill helps a coding agent decide what to build, in what order, and what evidence would justify accepting the change. It applies during design, implementation and review.

## How a passing test can certify the wrong outcome

Consider a registry that creates a permanent asset as soon as setup begins. A reinstall loses the local credential and creates a second asset. Support asks for a way to remove duplicates from the list. A filter can make the screen match the approved screenshot while maintenance history continues to accumulate under two identities. A “new or existing?” dialog gives the installer a way around the defect, at the cost of making every installer understand the registry.

Start one step earlier. Which event establishes that a physical asset exists in this registry? What evidence identifies it after reinstall? Who can authorize moving it to another site? The technician knows where the machine will be used. The system can resolve a trustworthy hardware match. An ambiguous legacy record may need a person with authority to resolve it. Giving all three decisions to the technician creates needless work. Silently guessing all three can corrupt ownership.

These questions also change the test. Start with the old record as it really existed, including its missing identifier. Interrupt enrollment, retry through the ordinary entry point, count the permanent records and open the original history. To claim that the device works, exercise the connection. Issuing a credential demonstrates only one step. Seeding a new identifier before the test silently removes the hardest part of the problem.

## Why another standing rule rarely helps

Once someone points to the split history, an agent can often explain the failure immediately. The counterexample supplied the missing acceptance criterion. Until then, the proposed button, existing data model and tests all reinforced the same assumption. A standing instruction to “avoid complexity” leaves the agent free to call the dialog simple because its code is short.

The skill moves that challenge to three decisions where it can still change the outcome.

1. **Before choosing a design**, trace the complaint to its cause. Pin down a starting state, an observable result and a side effect that must be prevented. Check the accepted behavior around it. If receiving software is independent of enrollment, try removing the dependency before designing a second release path.
2. **While implementing**, ask who has the information for each decision and at what point it becomes trustworthy. Compare removing, merging and reusing existing behavior by the total cost to operators and maintainers. Preserve the approved screen when the required change lives in its backing rule.
3. **Before delivery**, inspect the diff, use the normal route and examine the resulting data. What would give a product owner a concrete reason to send this back? Fix a substantiated problem and rerun the check that exposed it.

For a label change this can amount to checking the label in context and preserving its action. For a migration it may require old records, interrupted transitions and an independent reviewer. The work fits the consequence of being wrong. Architectural, visual and engineering review can all use the method within their existing responsibilities.

## Install and use

With a local checkout or extracted release, run the following **from the root of the target Git project** in a POSIX shell. Set the first variable to the absolute path of your extracted skill directory. This installs a project-scoped Codex skill.

```sh
src=/absolute/path/to/product-change-review
dest=.agents/skills/product-change-review
mkdir -p "$dest"
cp -R "$src/SKILL.md" "$src/references" "$src/LICENSE" "$dest/"
```

PowerShell equivalent:

```powershell
$src = 'D:/path/to/product-change-review'
$dest = '.agents/skills/product-change-review'
New-Item -ItemType Directory -Force $dest | Out-Null
Copy-Item "$src/SKILL.md","$src/references","$src/LICENSE" $dest -Recurse -Force
```

To use it across projects, set the destination to the product-change-review folder under your personal ~/.agents/skills directory. For teams that keep standing instructions, a single trigger can suffice: “Use product-change-review when a change affects a user workflow, business rule or reported product defect.”

Start a new Codex session in the target project. Ask, for example, “Use $product-change-review to review this change before I merge it. Customers still see two subscriptions after a retry.” Or point an agent that can read files directly to the installed SKILL.md. The skill uses the tools available in that session and needs no runtime package.

[Agent instructions](SKILL.md) · [Worked cases](references/review-cases.md) · [Evaluation setup and findings](evals/README.md) · [Agent Skills specification](https://agentskills.io/specification)
