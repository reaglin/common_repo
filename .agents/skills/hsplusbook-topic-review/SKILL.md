---
name: hsplusbook-topic-review
description: Review all topics of a high school PlusBook as a classroom teacher unless the user specifies a narrower scope. Use for evaluating whether Learn and Example teach the concepts and skills required by Exercise, including generated problems and quizzes, or for a topic-by-topic instructional review of a module or part. Use a general PlusBook audit for a software release review.
---

# HS PlusBook topic review

Answer one question for each topic. Could a high school student with the stated prerequisites use Learn and Example to solve and explain a fresh Exercise independently? Judge the teaching, the demonstration and the assessment separately. Report evidence of readiness, not a prediction of actual student outcomes.

## Identify the student's path

- Resolve the requested book, part, module and topic using the manifest, module file and item number, ID or title. Report the revision and relevant local edits. Ask for the smallest missing detail only when several targets fit. Use the actual course grade, sequence and prior instruction. Do not assume a teacher fills missing steps.
- A topic review covers every topic across all Parts and Modules of the named book by default, including the introduction, labs, capstones and module checks. Honor any explicit narrower scope. Inventory items in manifest order, including paid or held-back content when available in source. If only the book is missing, resolve it from context or ask which book. Treat investigations and module checks according to their purpose. Trace cumulative questions to previous instruction. Do not mark missing lesson tabs as defects on a check-only item.
- Follow the item's front matter under content/<book>/modules to its objectives, examples, exercises, quiz and references. Key names differ between books. Follow diagram tags, dynamic widgets and app registration through to the actual visualizer and generator. Check for a fallback renderer or a shared activity. If the implementation differs from its title, judge what it shows.
- Separate evidence from a running app, screenshots, tests and source inspection. Prefer interacting with the actual tabs when available. If rendering is unavailable, trace the code and flag unverified appearance or behavior. Never infer that something is missing solely because it is absent from the Markdown.

## Work backward from Exercise

1. State what the student must do in observable language. Read every practice question, answer, distractor, explanation and retry hint. Inspect graded generators, their distinct problem types, input rules and accepted answers. Sample ordinary and boundary cases when possible. Report the scope actually tested.
2. Independently solve representative problems before trusting the key. For writing or source analysis, outline a defensible response and evidence a teacher should accept. Trace each distinct demand to a Learn passage and what Example demonstrates. Include question IDs. Check in both directions for assessed skills that were never taught and objectives never assessed.
3. Decide whether a new question asks for reasonable transfer or introduces a new procedure, vocabulary item, representation or prerequisite. Credit prior learning when you can name the lesson. An assessment error needs its own correction even when the teaching is excellent.

## Read Learn like a student

Check accuracy, age-appropriate language, context, sequencing, unfamiliar terms, symbols and units. Identify the first step a novice would have to guess. Check whether a worked explanation shows why the method works and how to check the result. Inspect figures, legends, captions, readable labels, alternatives to color and the connection between prose and image. Verify important subject claims against authoritative sources when needed. Distinguish measurements, estimates, illustrative values and interpretations.

## Try Example like a teacher

Follow the student's directions from the default state. Reproduce a worked example, then change a meaningful input or compare a contrasting case. Ask what the learner should predict, what changes visibly and what they can conclude. Check whether controls permit the stated inputs, outputs match the labels, and the relevant effect is visible without revealing a graded answer. For a static example, trace the explanation and test transfer with a different case.

Choose the representation the subject needs. A history student might compare the audiences of two primary sources. A math student might connect a graph to an equation. For an animation, check whether a learner can follow the sequence and identify the cause of a change. Recommend a new graphic or interaction only when it resolves an identified learning problem.

Use Standards for instructor expectations, Reference and glossary for accessible support, and Feedback for reporting a reproducible issue. State when an essential resource is hidden, inaccessible or outside the student's course access. Do not count teacher keys, optional AI, hidden code or a solution revealed after submission as instruction before practice.

## Deliver a teacher's judgment

Lead with the topic, objective and one verdict.

- **Ready** — a student has a supported route to every essential demand and a way to check understanding.
- **Needs revision** — the student has a plausible route, but a specific teaching, example or assessment gap makes it unreliable.
- **Blocked** — a required skill has no taught route, a mandatory task is impossible, or grading rejects a valid solution with no workable path.
- **Insufficient evidence** — missing materials prevent a defensible judgment. State what was available and what would resolve it.

Include a compact table linking each demand or question group to Learn evidence, Example behavior and the remaining gap. Cite item IDs, headings, control names or source locations. Preserve what works. Prioritize findings by their effect on the learner. For each substantive gap give a likely misconception, a concrete fix such as replacement text or a visual change, and a check that would demonstrate improvement. End with a fresh transfer question and a short teacher answer or scoring criterion. Label any proposed content clearly.

For one item, default to a review in the response. For a whole book or batch, maintain a durable, book-specific improvement tracker in the requested location or beside the book repository. Record item ID, verdict, evidence, proposed change, verification step and implementation status separately. Keep previous decisions and distinguish recommendations from implemented work. Reconcile the final inventory against the manifest, list missing or duplicate IDs and report totals by verdict and item kind. Link the tracker in the response. For a batch, keep a small coverage table and checkpoint completed topics with revision, verdict, evidence and next unreviewed item. Distinguish sampled, pending and fully reviewed work. Reuse current evidence on resumption. Never average away a blocked topic.

Keep evaluation separate from implementation. When corrections are requested, identify the authoritative source, preserve learner IDs and check all users of shared widgets. Re-test affected questions, generated content and rendered behavior. A clean build alone cannot establish instructional readiness. Review alone does not authorize changing the book, submitting feedback, committing or publishing.
