# Visualization report and illustration briefs

Save one UTF-8 Markdown report per book under `CODEX_REVIEW/VISUALIZATION/<repository>.md` at the portfolio root unless another destination is requested. Create directories as needed. Preserve earlier reports and concurrent work. Link reports in `CODEX_REVIEW/VISUALIZATION/README.md` with date, revisions, coverage and counts of image prompts and other recommendations. Local ignored files may need separate sharing.

## Report structure

- Identify the book, revision, level, review scope, source and render evidence, and limitations.
- Provide a prioritized table linking each stable ID to its topic, proposed visual, expected benefit and disposition. Use consistent IDs such as `HSFineArtsPlus-VIS-001`. Preserve existing IDs on re-review.
- Account for inspected topics compactly by module or ranges. Distinguish proposed images, existing visuals sufficient, no visual needed, alternative treatment and unassessed items. Explain consequential decisions to skip art. If no image would help, report that result.
- Include the full briefs below. Separate interactive or precise rendering recommendations from the image prompt count. Flag any missing information that would block production.

## One brief per distinct image

### ID and short title

**Placement.** Name the repository, commit, Part, Module, topic number and stable item ID, tab, nearby heading and a short exact text anchor or control state. Specify before, after or replace. Cite the repository-relative source path, generator or registration point and intended asset path. Mark proposed paths and dimensions as such. Never invent an existing slot.

**Learning benefit.** State the task, current evidence, predicted misunderstanding and the feature that resolves it. Explain why this form works better than the closest alternative. Give one learner-facing observation question and a fresh transfer task with an observable success criterion for the teacher. Keep the answer out of the illustration prompt when it would undermine the task.

**Production requirements.** Specify aspect ratio, pixels, format, background, expected display size and safe areas. Provide a unique proposed return filename under `Neon_Images/` unless the active request specifies a different location. Distinguish the return file from the eventual in-book destination. List any reference material, source links, required facts, uncertainties and checks. State which elements the app will draw and where.

**Prompt for Neon.** Give one copy-ready fenced text block per asset. Include the learner level, visual purpose, subject, arrangement, view, focal point, relevant relationships, controlled differences, style, exclusions, label-safe regions, dimensions and return filename. Specify exactly what should remain identical across panels. Avoid vague directions like “make this educational.” Do not assume access to this report, prior chat or unnamed reference images. If a reference is essential, identify the file and flag it for attachment.

**Integration and verification.** Supply draft caption, short alt text and a longer equivalent if needed. Provide concrete checks for factual accuracy, legibility at actual size, cropping, contrast across themes, non-color cues and assessment leakage. Explain what would cause rejection. Leave production and testing status accurate.

## Example of prompt specificity

For a hypothetical lesson on recognizing surface texture, the key comparison is whether changing light reveals relief. A transfer check asks the student to choose a lighting direction for photographing a different embossed object and explain which detail should become visible.

```text
Create one 1600 × 900 PNG for a high school visual arts lesson. Show two aligned, equally sized close-ups of the same matte ivory paper embossed with a simple raised leaf. Use a straight-on camera, identical crop, neutral gray surround and identical leaf shape, vein positions and relief depth. In the left view use soft frontal light. In the right view move the light to a low angle from the left so the raised veins cast short shadows to the right. Keep the paper color and overall exposure consistent. Preserve a clear upper margin of 12 percent in both panels for app labels. No printed marks, text, arrows, watermarks or extra objects. Return as Neon_Images/example-paper-lighting.png.
```

Reject if the vein geometry differs between panels or the apparent texture comes from printed lines. A registered pair rendered from one relief model is preferable if an illustrator cannot hold the geometry fixed.

## Handoff

These reports are draft recommendations. Check `CODEX_REVIEW/IMAGE_REQUESTS/TEMPLATE.md` and existing requests for compatibility. For an HS request selected for queueing, follow the shared plan and `docs/HS-IMAGE-PROMPTS.md`. Recheck the queue before allocating a number, map the stable ID to that number, and link the detailed brief using the existing template. Keep college requests out of the HS queue. Never mark a proposed image generated, approved or integrated without evidence.
