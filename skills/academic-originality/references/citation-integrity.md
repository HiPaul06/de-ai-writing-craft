# Citation Hygiene, Similarity & AIGC Reports, and Academic Integrity Checklist

Use this reference when auditing an assignment, thesis, or research paper before submission.

---

## 1. Citation & Attribution Audit Checklist

1. **1-to-1 Reference Match:**
   - Every in-text citation appears in the final reference list (no orphan citations).
   - Every reference-list entry is actually cited in the body text (unless the venue asks for a broader bibliography).
   - Author spelling and publication year match identically between in-text and reference list.
2. **Scope of Attribution:**
   - Make clear where a source's claim starts and ends versus where your own analysis begins.
   - Do not tack a single citation onto the end of a five-sentence paragraph if all five sentences came from that source (or mix two uncited sources with your own conclusion).
3. **Direct Quotes:**
   - Use quotation marks (or block quote formatting per style guide) for exact lifted phrases.
   - Include page numbers (or paragraph/section numbers for web sources) where required by APA/Harvard/Chicago.
   - Keep direct quotes sparing—quote only when exact phrasing is analytically necessary (definitions, interview transcripts, policy wording, distinctive concepts).
4. **Secondary Citations (转引):**
   - If you read Paper B citing Paper A and did not read Paper A yourself, do not pretend you read Paper A. Either locate and read Paper A, or cite explicitly as a secondary citation (`Author A, Year, cited in Author B, Year`).
5. **Style Consistency:**
   - Stick to one referencing convention throughout the entire document (e.g., Harvard, APA 7th, IEEE, Chicago, or Chinese GB/T 7714)—never mix `(Author, 2024)` and `[1]` in the same paper.
6. **Zero Hallucinated Sources:**
   - Every cited work must come from a real source verified by the author. Mark any unverified claim or placeholder citation clearly as `[需要核实出处 / citation needed]` until confirmed.

---

## 2. Interpreting Turnitin / CNKI (知网) Similarity Reports

Similarity percentage alone is not a plagiarism verdict; **where and how** matches cluster is what markers inspect.

### Usually Acceptable / Benign Matches
- Reference list / bibliography entries
- Standard section titles, cover-page templates, institutional declarations, or ethics boilerplate
- Short common academic phrases (`on the other hand`, `as shown in Figure 1`, `综上所述` — benign for plagiarism overlap, though still a stylometric AI cliché to clean up in prose)
- Properly quoted, short, attributed passages

### High-Risk Matches That Must Be Fixed
- **Contiguous unquoted blocks** (multiple clauses or full sentences matching a single web page, journal article, or prior student paper)
- **Single-source heavy overlap** (e.g., 5%+ coming from one uncited or lightly edited source)
- **Mosaic / Patchwriting** (alternating 4–8 word matched fragments stitched together from one or more sources)
- **Translated borrowing** (translating a Chinese paper into English—or English into Chinese—without citing the original source is still plagiarism)

---

## 3. Interpreting Chinese AIGC Detection Reports (知网 / 维普 / 万方) & False-Positive Triage

Unlike text-matching plagiarism checks, Chinese AIGC detectors estimate statistical writing predictability (perplexity, structural uniformity, transition-word density, and syntactic regularity).

### Why Genuine Human Academic Writing Can Still Trigger False Positives
- Highly standardized Chinese academic prose (especially STEM methods, formal definitions, or textbook-like introductions) naturally exhibits low perplexity and smooth transitions, overlapping statistically with LLM output.
- Detector thresholds and training corpora differ sharply across platforms (CNKI, VIP, Wanfang) and shift across version updates; one platform's score does not equate to proof of misconduct.

### Common Non-Body False-Positive Zones (Check Submission Formatting Rules)
Before official submission, confirm with institutional guidelines whether non-body modules are excluded automatically or should be cleaned/separated for pre-checks:
- Cover pages, originality declarations, author biographies (`作者简介`), funding/grant numbers (`基金项目`), and acknowledgements (`致谢`)
- Reference lists, standardized ethics statements, dense formula blocks, raw code listings, and standardized nomenclature lists

### Compliant Remediation Workflow (For Flagged Body Paragraphs)
1. **Isolate flagged hotspots** (typically Abstract, Introduction, Literature Review, and Conclusion/Outlook—avoid rewriting clean Methods/Results unnecessarily).
2. **Avoid full-paragraph LLM re-rewrites:** Rewriting an entire paragraph from scratch with another LLM frequently keeps or raises AIGC risk. Preserve 30–50% of solid original human phrasing while refactoring flagged templates (`通过…从而…进而…` causal slides, boilerplate shells, subject-locked SVO chains, and roll-call literature summaries).
3. **Anchor in real study specifics:** Replace generic textbook sentences with concrete parameters, sample constraints, experimental observations, or specific theoretical tensions from the author's own research (never invent facts).
4. **Keep scholarly register intact:** Never inject casual slang, deliberate typos, invisible characters, or meaningless padding hedges (`似乎在某种程度上粗略观察`)—these harm academic quality and fail human review.

---

## 4. Self-Plagiarism & Coursework Boundaries

- Reusing your own earlier submitted assignment (even from another module or earlier intake) without explicit instructor permission is typically penalized as self-plagiarism / double submission.
- If building legitimately on your own earlier approved work (such as a Project Proposal leading into a Research Report or Final Report), check module guidelines on allowed reuse and clearly expand/update rather than pasting unchanged prose.

---

## 5. Institutional AI-Use & Pre-Submission Safety

- **Check module policy first:** Many universities permit bounded AI support (brainstorming, outlining, language clarity feedback) provided it is transparently declared (e.g., via a GenAI Use Log), while prohibiting submitting unverified AI-written work as one's own.
- **Submission security:** Never upload unpublished assignments, theses, or confidential data to unverified "free plagiarism/AIGC checker" websites—some store uploads in shared databases or leak manuscripts. Use only university-approved draft checkers or reputable official channels.
- **Final Author Ownership Check:** Before submitting, verify that you can explain every table, metric, citation, and technical choice in the paper if asked during a viva, presentation, or supervision meeting.
