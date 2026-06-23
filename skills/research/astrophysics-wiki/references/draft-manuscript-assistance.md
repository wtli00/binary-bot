# Assisting with Draft Manuscript Sections

When the user asks for help writing a section of their own draft paper (conclusion, abstract revision, discussion paragraph, etc.), follow this workflow.

## Workflow

1. **Extract the full text of the draft PDF.** Use `pdftotext -layout` (fitz/pymupdf may not be available on macOS). Read the entire paper — do not stop at the target section header.

2. **Identify existing sentences to avoid.** The user's instruction "不要复用文中(abstract或introduction等)的句子" means: the new section must not reuse verbatim or near-verbatim sentences from the abstract, introduction, or any other existing section. Before drafting, inventory the key phrasings in the abstract and introduction that the new section must steer clear of.

3. **Check the target section.** Often the section heading exists but the body is empty (e.g., "4. CONCLUSION" with blank space before "ACKNOWLEDGMENTS"). Confirm whether you're filling a hole or revising existing text.

4. **Draft concisely.** ApJ Letters expects compact conclusions. Avoid:
   - Re-stating the abstract
   - Repeating methodology details already in §2
   - Speculative claims beyond what the paper established
   - Inflated certainty

5. **Provide 2–3 alternatives** with different emphases (e.g., observation-driven vs. mechanism-driven, long vs. short). Label them clearly. The user picks or requests a merge.

6. **After user feedback, apply revisions directly to the source.** For LaTeX manuscripts, use `patch` to insert the conclusion into the `.tex` file, not just the extracted text buffer.

## Pitfalls

- **Don't draft from only the section header and your memory of the discussion.** Always re-read the full paper — your memory of what was said where is unreliable.
- **"Thermally stable accretion disk" and similar technical descriptors are fine to reuse** — they are physical descriptions, not stylistic echoes. The avoidance rule targets complete sentence structures, not unavoidable technical terms.
- **When the conclusion section is empty in the PDF**, the user almost certainly wants text to paste into the LaTeX source, not a PDF edit. Offer to locate and patch the `.tex` file after the user approves the text.
- **Don't add uncited editorial caveats to mechanisms.** When the user mentions a mechanism (especially one in scare quotes like "lift"), they are signaling skepticism while keeping it viable. Do not inject statements like "though its assumptions have not been independently verified" without a specific citation to back them. Let the user's language carry the weight.
- **Distinguish observational results from theoretical mechanisms before restructuring.** When the user supplies a list of possible causes for a phenomenon, check whether each item is an observation, a condition, or a mechanism. Example from 2026-06-15 session: "reaching a transition radius" (Suleimanov+2024) is an observational correlation, not a theoretical mechanism alongside Lubow 1992 mode coupling and Montgomery 2010 lift. Flattening them into a parallel mechanism list misrepresents the user's intended logic.
- **Don't replace the user's plain language with artificially formal synonyms.** The user prefers direct, natural language. Don't rewrite "clues" as "lines of evidence," "suggests" as "is indicative of," etc. The formal-sounding version is not better.
- **Avoid numbered stage enumeration in conclusions.** Use natural sentence flow with semicolons and transitional phrases rather than (i), (ii), (iii) numbering. Numbered stages feel procedural, not conclusive.
- **Don't over-expand concise user text.** When the user supplies a compact sentence (e.g., one sentence listing an observation + two candidate mechanisms), do not expand it into a multi-sentence paragraph with standalone framing sentences. The user will tell you if something needs elaboration. Compact is often deliberate.
- **Prefer passive voice for externally-driven disk transitions.** The disk doesn't spontaneously become eccentric — it is deformed by the 3:1 resonance. Use "is deformed into an eccentric configuration," not "becomes eccentric."
- **Avoid repeating the same key word in adjacent sentences.** Users notice when "onset" or "configuration" appears twice in close proximity. Vary vocabulary or restructure.
- **Avoid awkward participial constructions.** When a clause like "collapsing it back to the minimal state" reads oddly, convert the participle to a noun: "drives its collapse back to the minimal state." The noun form is cleaner for events (collapse, disruption, emergence) than the -ing participle.
