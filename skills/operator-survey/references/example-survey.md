# Survey: first session

It settles what a new user sees first.

Landscape: the [onboarding doc](../../docs/onboarding.md) is half written. Sign-in and the task model are decided; the first screen, its rows and its empty state are not. Storage design starts next and depends on the first question.

===

## Blocking

### Q-sync. BLOCKING. Do drafts sync across devices?

Why: no user has asked for sync; that is from the [feedback log](../../docs/feedback.md#drafts), not from interviews.
Impact: the storage design waits. Choosing wrong means migrating stored drafts.

- A. No, drafts stay on the device. **(rec)**
- B. Yes, like saved items. Needs conflict handling when two devices edit one draft.

Why A: no user has asked for sync, and adding it later does not break stored drafts.

Answer:

===

## Work continues on these

### Q-layout. Which view leads the first session?

Why: the onboarding doc must name the [first screen](../../docs/onboarding.md#first-session), and the [navigation decisions](../../docs/decisions/navigation.md) do not cover it.
Situation: a new user signs in with three tasks due this week and nothing done yet.
Impact: the doc is written with A. Switching rewrites one section.

- A. Task list. Faster scanning; weaker chronology. **(rec)**
- B. Timeline. Clearer sequence; harder to find unrelated tasks.

Why A: the first session is about picking a task.

Answer:

---

### Q-fields. What does a task row show?

Why: the row is drawn in the [mock](../../mocks/home.html) but no doc says which parts are required. Untested with users.
Impact: the doc lists title and due date, as drawn. Each is a one-line change.

Recommendation: title and due date. **(rec)** They identify the task and its urgency without crowding the row.

Answer:

- [ ] Title
- [ ] Due date
- [ ] Assignee
- [ ] Tags

Additions or qualifications:

---

### Q-copy. Confirm or change the empty-state wording

Why: the [empty state](../../docs/onboarding.md#empty-state) has no agreed copy.
Impact: the draft uses these lines. Each is one string to change.

Recommendation: keep the draft wording and no illustration. **(rec)** It gives one clear next action.

Answer:

- Heading "Nothing to do yet":
- Button "Add your first task":
- No illustration:

Alternatives or qualifications:
