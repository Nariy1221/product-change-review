# product-change-review

[简体中文](README.zh-CN.md)

Six problems recur when teams use AI agents to develop a product over time.

- Users inherit decisions the system has enough information to make.
- A restriction that could be removed acquires its own workflow and branches.
- A fix clears the symptom while leaving its cause in place.
- A feature change undoes a previously accepted design.
- Tests follow the implementation, leaving the business goal without an independent check.
- The agent questions the design only after the product owner points out the mistake.

Similar problems turn up in attendance systems, payroll, people pickers and device registries. An attendance screen gets a cleaner layout, but somebody still has to confirm facts the system already knows. A terminal can finally receive updates before activation, but now there is a separate update workflow to maintain. Duplicate devices disappear from a list while the history of one physical machine remains split across two records.

All three changes can pass their tests. The selector works, the special workflow completes, and the filtered list matches expectations. The tests follow the implementation the developer chose. Somewhere along the way, the original problem lost its acceptance criterion. Ask the agent “Why does the user have to choose?” or “Where did the original history go?” and it can often explain the failure immediately. It could have made that judgment before implementation.

Standing project instructions cover engineering constraints. Architects work on the domain model, designers work on the interaction, and reviewers check the code. One question runs through all of those responsibilities: **by the time the change reaches the user, are we still solving the problem they raised?** An instruction in AGENTS.md to avoid unnecessary complexity leaves open which restriction can be removed and which button asks the user to make a decision the system could make. This skill brings those questions into the decisions made during design, implementation and acceptance.

| Role or tool | Primary responsibility |
| --- | --- |
| AGENTS.md | Standing development practices and engineering constraints |
| Architect | Technical architecture and domain models |
| Designer | Visual and interaction design |
| Developer | Implementation |
| Code reviewer | Code correctness and engineering quality |
| product-change-review | Across these roles, judge whether the change addresses the right problem, whether the design fits, and what complexity it adds |

Development guidelines have traditionally helped agents do the work correctly. This skill helps an agent judge whether it is doing the right work in the first place.

## 1. Understand why the user asked

A user might be reporting a problem, suggesting a solution or giving an example. If those are treated as interchangeable, the first remedy they mention can become a feature by default.

| What the user reports | The apparent request | What they need to accomplish |
| --- | --- | --- |
| Copying every build to a device is a nuisance | Add automatic updates | Reduce the cost of this iteration and the ones that follow |
| An inactive device cannot update | Allow updates before activation | Distribute software independently of business activation |
| Two device accounts conflict | Fix the conflict message | Keep one identity and a continuous history for the physical machine |
| Recording attendance takes too much work | Improve the attendance screen | Reduce what staff have to understand and confirm |

The first row also tells us something about delivery order. If the activation workflow still needs work, shipping the updater first makes the next correction available remotely. The same feature list delivered in reverse order means carrying every intermediate build to the device.

“The returns screen is too complicated” could lead an agent to remove half its fields. Watch a clerk use it and a different problem might emerge: they have the receipt in hand but must choose a refund policy the register already knows. An approved policy can settle that choice without another question. If the policy is silent about a gift with no receipt, the useful question is what the clerk should be able to give the customer in that case. The choice between store credit and a cash refund changes the transaction. The position of the receipt field can be tried and adjusted by the implementer. [Worked decision](references/review-cases.md)

## 2. Challenge the restriction behind the design

An agent can easily take the existing architecture, workflow and historical implementation as givens. With “inactive devices cannot update” as a premise, a special branch for inactive devices looks like a natural fix. The terminal can update, and the team now owns two paths.

Before adding one, ask whether removing a restriction would solve the problem. Could existing paths be merged? Could an existing component or capability do the job? Add a design when a need remains. If software distribution depends on release eligibility and package verification, remove the updater's dependency on activation and keep those checks. Count the steps an operator has to take, the paths the system has to support, and the work they create later. Counting lines in the patch alone can give the opposite answer.

## 3. Decide who can actually make each judgment

An installer looking at “Is this a new or existing device?” may know perfectly well that the machine is old and have no idea which registry record belongs to it. Making the selector easier to operate gives the installer no additional evidence.

| Decision | Who has the evidence or authority? |
| --- | --- |
| Is a new release available? | The system can check the release information |
| Is this the original device? | The system can match a trustworthy device identity |
| Where will the device be used? | The user knows the intended site |
| What happens to the previous binding? | The system applies the agreed binding rules |
| May a consequential transfer proceed? | A user with the relevant authority decides |
| Is the device eligible for use? | The system checks which business conditions have been met |

**When the system can determine something reliably, asking the user to select it again gives them needless work.** Intent and authorization belong to people. If the evidence for an old record is inconclusive, involve an authorized person when that particular match needs resolving. Before adding a button, selector or confirmation, ask what the user knows that the system genuinely needs and cannot reliably establish.

## 4. Identify the facts a local fix must preserve

A device-account conflict may look like a message that needs rewriting. Credentials can be reissued and ownership can change while the history of a physical machine must remain continuous. If starting setup creates a permanent record, one interruption and retry can create a second record. Find the point where the evidence is sufficient to establish a lasting business fact.

| Domain | An invariant a project might need |
| --- | --- |
| Device management | Each physical device has one permanent record |
| Personnel | Different assignments held by one person preserve that person's identity |
| Attendance | When attendance is counted per person per day, one person cannot earn the same day's attendance twice |
| Payroll | Calculations follow the agreed compensation rules |
| Permissions | The change preserves the boundaries on who may access which data |
| Software distribution | When the product supports independent distribution, updates remain independent of activation |

The project's own business rules determine which invariants apply. A person holding two assignments on the same day may need to appear under both for staffing purposes. A daily allowance payable once per person must still be counted once. Understanding that distinction tells the developer whether to change the calculation or the people picker.

## 5. Draw the boundary around the change

In a long-running project, an agent concentrating on today's request can miss why an earlier design was accepted. Look at the component, approved prototype, previously accepted version and actual behavior. Distinguish **what must change, what must survive, and what is outside the request**.

Suppose an existing people picker needs to include contractors. Eligibility must change. The accepted search, ordering, keyboard interaction and access boundaries should survive. Redesigning the whole screen lies outside the request. When an existing design causes a demonstrated problem, there is a reason to correct it. Having the file open for another change does not supply that reason.

## 6. Set acceptance criteria independently of the implementation

The desired business outcome can be stated before a patch is selected. If the implementation gets to define what counts as correct after it is written, even a workaround can acquire a full suite of passing tests.

| A check that could pass | The outcome acceptance needs to establish |
| --- | --- |
| Duplicate devices can be hidden | A retry creates no duplicate permanent record and the original history remains continuous |
| A certificate can be issued | The device can connect and be used |
| The new-or-existing selector works | Routine installation requires no knowledge of internal registration types |
| The update button responds | Devices in different activation states can use the same update logic |
| The screenshot has no layout defects | A user can complete the task from the ordinary entry point without needless steps |

Start the duplicate-device check in the state in which the failure occurred. If the old version left a record without the new identifier, leave it missing. Reinstall through the usual entry point, interrupt setup, retry, then count the permanent records and open the original history. A fixture that supplies the new identifier has already solved the hardest part on behalf of the new code. Ten more tests with the same fixture tell us little about the original failure.

## 7. Before delivery, ask why a product owner might reject the change

An agent can often explain a mistake as soon as the owner supplies a counterexample. “Does the new-or-existing selector work?” and “What evidence does the installer have for that choice?” lead to different designs. The second question belongs before the selector is built.

Take the acceptance perspective again before delivery. Walk the actual workflow and inspect the diff, the data that changed, the previous behavior and the user experience. If a simpler solution covers the whole need, use it. If a test would pass both before and after the fix, add a check that can tell the difference. Correct a concrete problem and verify the part it affected.

## Audience and context boundaries

A visitor reading a museum’s loan-intake checklist knows the condition of the crate. They have never seen the draft that sent every crate to conservation. If an intact crate now goes straight to recording its seal number, the form can simply take them there. An extra notice about the abandoned approval step makes them interpret a decision that was settled before they arrived.

The partner museum using last year's checklist has a different problem. Without a change notice, staff may keep sending every crate to conservation. They need the affected edition, the new referral rule and its effective date. A developer receiving the assignment for the first time needs the complete current behavior, including what happens when a crate *is* damaged. “Update the second step” is useful only if the recipient actually has the version containing that step. Read each deliverable with the materials available on the receiving side and try to take the next action. [Worked example](references/review-cases.md)

## Applying the method during development

| When | The decision to make |
| --- | --- |
| Before development · Review the request and design | Establish the goal, who owns each decision, the invariants, the change boundary and what would count as success |
| During development · Implement a sufficient change | Look for a restriction to remove, paths to merge or a capability to reuse. Preserve accepted work and fix the mechanism that produces the failure |
| Before delivery · Verify the outcome and challenge the result | Compare the old and new behavior through the real workflow, including any new steps or side effects |

## Keep review proportionate

For an ordinary defect, style adjustment or small feature, the person making the change can check the affected path directly. A button-label edit calls for checking the wording and the existing action. Major workflows, identities, permissions or data-model changes may justify an independent reviewer. A design report for every small fix, approval for every button or a repository-wide audit for every change would add the very work the method aims to save. For consequential changes, the acceptance decision needs observable results beyond the developer's assurance that the rules were followed.

| When review goes too far | A proportionate response |
| --- | --- |
| A design report for every small defect | Let the implementer make a brief check |
| Owner approval for every button | Use the agreed rules and existing authority |
| A repository-wide audit for every edit | Follow the business path the edit affects |
| Refusing a necessary fix for fear of regression | Preserve accepted behavior while correcting the demonstrated fault |
| Multiple agents on every iteration | Seek independent review when the impact warrants it |
| More tests just to finish a checklist | Choose a check that can tell whether the user’s goal was met |

## What a small paired evaluation found

Three tasks covered a ticket delivery design, an audio export preset and a label edit. Both groups recognized that a successful enqueue cannot prove delivery, and both considered duplicate receipts. In the hands-on run, only the skill group reported reproducing the premature “Delivered” label and duplicate analytics entry against the supplied program. That gave the reviewer an observable false label and a double count. In a separate fixed-model run, the skill group also proposed inspecting state after reload and checking whether confirmation and analytics were saved together after an interrupted receipt write. Those were proposed checks. Neither was executed. Both groups' audio and label changes passed the same checks.

Across all three tasks, the fixed-model run produced 666 output tokens at baseline and 967 with the skill. The evaluation did not measure total working time, rework or end-to-end development cost. In this small sample, the clearest difference was how specifically the answers established what to verify. [Evaluation and paired answers](evals/README.md)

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
