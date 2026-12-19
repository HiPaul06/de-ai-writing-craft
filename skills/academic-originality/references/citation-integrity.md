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
5. **Style Consistency & Anti-Hybridization Firewall (严禁引文体例缝合):**
   - Stick to one pure referencing convention throughout the entire document—never mix `(Author, 2024)` and `[1]`, and never disguise numbered bibliography footnotes as standard APA 7:
     - **Author-Date systems (APA 7th / Harvard / Chicago Author-Date):** Citations belong **in-text** (`(Author, 2024)` / `（作者，2024）`), with exact page or chapter numbers for every direct quote (`(Chen, 1933, p. 516)` / `（陈寅恪，1933，页516）`). Footnotes in APA 7 are reserved strictly for substantive content notes or copyright attribution, **not** bibliographic pointers. Key **APA 7th vs APA 6th** differences: APA 7 omits publisher city (`中华书局。` not `北京：中华书局。`), uses `et al.` / `等` from the first citation for 3+ authors, drops `Retrieved from`, adds original-work era/year for classics/reprints (`（原著出版于1943年）`), and sorts Chinese references by stroke count (Traditional) or Pinyin (Simplified); journal articles never list a publisher. If a course explicitly demands "APA-formatted footnotes," clarify that it is a course-specific hybrid before delivering it.
     - **Author-Page systems (MLA 9th — English Literature & Humanities):** Citations belong **in-text** as `(Author page)` with **no publication year, no comma, and no `p.`** (`(Orwell 4)`, or just `(4)` when the author is named in the sentence), paired with a `Works Cited` list—never hybridize MLA into APA `(Orwell, 1936, p. 4)`.
     - **Notes-Bibliography systems (Chicago Notes / 传统中文文史注释):** Numbered superscript footnotes give full publication details (author, dynasty if classical, title, place, publisher, year, volume/page) on first mention and a shortened form on subsequent mentions, paired with a categorized `参考书目 / Bibliography`.
     - **Sequential-Numeric systems (GB/T 7714 / IEEE / Vancouver):** Inline `[1]` pointers map 1-to-1 to a single numbered reference list at the end, without duplicating a separate footnote bibliography.
6. **Clause-Level Attribution Scope Audit (逐分句证据对齐):**
   - Inspect every cited multi-clause sentence clause by clause: confirm the attached citation actually supports **every factual claim** in that sentence—not just the first half while smuggling an uncited extension into the second half (e.g., citing a dynastic chronicle for Event A, then adding an unsupported international-history or later-dynasty generalization after the comma).
7. **Zero Hallucinated Sources:**
   - Every cited work must come from a real source verified by the author. Mark any unverified claim or placeholder citation clearly as `[需要核实出处 / citation needed]` until confirmed.

---

## 2. Live Source Verification Protocol, Authority Hierarchy & Edition Integrity

When verifying or compiling references online (especially when producing an Evidence Checklist or auditing an AI-assisted draft), apply six cross-disciplinary verification controls:

### A. No "Snippet-Only" Guessing + Mandatory DOI Title-Match & Retraction Check (严禁凭摘要定案与假 DOI 张冠李戴)
- Search engine summaries, AI overviews, and redirect links frequently truncate qualifiers, alter quotation wording by 1–2 characters, misreport publication years, or cite a secondary article that merely mentions the target title. LLMs also frequently generate **syntactically valid DOIs (`10.xxxx/...`) that resolve to a completely unrelated paper**.
- **Hard Rule:** Resolve canonical URLs **and every DOI (`https://doi.org/<doi>` or Crossref metadata)**, open the actual full-text webpage, PDF, or scanned folio, and confirm that the **resolved title, authors, year, volume/issue/page, and verbatim quotation** all match the cited work—while checking for any `Retracted` or `Expression of Concern` banner. If full text cannot be accessed, **never** guess DOIs, page numbers, or quotes from snippets—flag the access limit explicitly.

### B. The 4 "Fake-Accessible" HTTP 200 Traps (HTTP 200 ≠ 可直读全文)
Before telling a user a link is "free, no-login, full text," check for four silent failure modes that all return `HTTP 200`:
1. **Login / Paywall / Campus-IP Walls:** Publisher landing pages, CNKI/Wanfang, or institutional databases often return `HTTP 200` on abstract pages while blocking full text behind login or campus IP.
2. **Digital-Library Borrow Locks:** On Internet Archive (`archive.org`), items tagged with `inlibrary`, `lending`, `printdisabled`, or `access-restricted-item: true` return `HTTP 200` on `/details/<id>` but lock full reading behind account borrowing. Always check `/metadata/<id>` to confirm `locked=False` (open public collection) before calling an Archive.org scan "no-login."
3. **0-Byte / Broken / HTML-Error PDFs:** Never trust a `<meta name="citation_pdf_url">` or download button blindly. Fetch headers/bytes to confirm non-zero size and real `%PDF` content (some journal sites advertise a PDF link that returns `0 bytes` for back issues).
4. **Wrong-File PDFs:** Open and visually inspect page 1 and the target page of any downloaded PDF to confirm title, author, and target quote actually match—institutional repository filenames (e.g., opaque hashes) are easy to confuse with adjacent articles in the same journal issue.

### C. 3-Tier Source Authority Hierarchy (权威来源分级)
- **Tier 1 (Preferred for formal citation & verification):** Official publisher/journal repositories (DOI, PubMed/PMC, IEEE/ACM, university journal portals, academy archives such as Academia Sinica IHP or PKU Journal), open national/university library digitized editions (e.g., National Library of China, Harvard-Yenching, Library of Congress, Gallica, or open non-locked university scans on Internet Archive), and official statistical/legal agencies.
- **Tier 2 (Acceptable with transparent labeling):** Verified open preprints (arXiv, SSRN, OSF), official journal metadata pages paired with verified full-text scholarly mirrors, or peer-reviewed secondary journal articles corroborating an excerpt (must be explicitly labeled as mirror or secondary corroboration).
- **Tier 3 (Discovery only — NEVER cite as an authoritative reference):** Wikipedia, Wikisource, Baidu Baike, personal blogs, and content farms. They may help locate chapter numbers or keywords during research, but final bibliographies and evidence checklists should be upgraded to Tier 1–2 editions/repositories.

### D. Secondary-Quote Firewall (二手转引防火墙)
- If you verified a quote inside Paper B (which quotes Paper A), do **not** present Paper B's page number as Paper A's original page, and do **not** claim you inspected Paper A directly. Either locate and inspect Paper A's full text, cite it explicitly as a secondary citation (`Author A, Year, cited in Author B, Year`), or label it transparently in the evidence checklist as `学界文献二手互证（原刊全文需校园库核对）`.

### E. Edition, Censorship, Translation & Revision Discipline (版本、删改与口径校核)
- **Classical, historical, legal, and translated texts** often diverge materially across editions:
  - Historical collections edited under later political censorship (e.g., Qing *Siku Quanshu* `四库全书` deleting sensitive terms in Song/Liao/Jin/Ming texts, or *Liao Shi Yujie* `辽史语解` altering Khitan personal names) can omit or rewrite key passages. Cross-check against uncensored earlier transmissions (e.g., Ming/early-Qing manuscripts/woodblocks) or modern critical editions—and inspect actual scanned page images rather than trusting garbled OCR on vertical woodblock prints.
  - Statutes, clinical guidelines, technical standards, and statistical series change across revisions; always record exact edition/version/effective date.
- **Dual-edition transparency:** When formal footnotes cite a copyrighted modern critical edition (standard academic practice) while an open verification checklist links an open library scan of an earlier woodblock/manuscript edition, state the edition mapping and punctuation/variant-character differences clearly rather than presenting modern punctuated text as a literal transcript of the woodblock scan.

### F. Evidence Verification Checklist Standard (When Requested)
When delivering a verifiable source checklist alongside a paper, record per citation: (1) exact reference entry matching the paper 1-to-1, (2) verified canonical URL + honest access tier (`免登录公开全文` / `开放馆藏扫描` / `官方书目页＋公开镜像` / `需校园库`), (3) edition/catalog metadata (institution, publisher/carver, year, volume/page), (4) verbatim verified excerpt, and (5) exact claim supported in the essay.

---

## 3. Interpreting Turnitin / CNKI (知网) Similarity Reports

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

## 4. Interpreting Chinese AIGC Detection Reports (知网 / 维普 / 万方) & False-Positive Triage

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

## 5. Self-Plagiarism & Coursework Boundaries

- Reusing your own earlier submitted assignment (even from another module or earlier intake) without explicit instructor permission is typically penalized as self-plagiarism / double submission.
- If building legitimately on your own earlier approved work (such as a Project Proposal leading into a Research Report or Final Report), check module guidelines on allowed reuse and clearly expand/update rather than pasting unchanged prose.

---

## 6. Institutional AI-Use & Pre-Submission Safety

- **Check module policy first:** Many universities permit bounded AI support (brainstorming, outlining, language clarity feedback) provided it is transparently declared (e.g., via a GenAI Use Log), while prohibiting submitting unverified AI-written work as one's own.
- **Submission security:** Never upload unpublished assignments, theses, or confidential data to unverified "free plagiarism/AIGC checker" websites—some store uploads in shared databases or leak manuscripts. Use only university-approved draft checkers or reputable official channels.
- **Final Author Ownership Check:** Before submitting, verify that you can explain every table, metric, citation, and technical choice in the paper if asked during a viva, presentation, or supervision meeting.
