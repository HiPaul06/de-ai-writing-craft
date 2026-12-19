#!/usr/bin/env python3
"""
Local, 100% offline bilingual (English & Chinese) stylometry, register, and AI-pattern auditor (v4.0.0).
Python standard library only. Zero network calls. Zero external uploads.

Usage:
  python stylometry_audit.py <path-or-dir>... [--lang auto|en|zh]
                             [--profile auto|plain|formal|student|general|academic|narrative]
                             [--layout auto|markdown|lines]
                             [--source <prompt-or-notes.md> ...]
                             [--start "## Abstract"] [--end "## References"]
                             [--out before.json] [--compare before.json]
                             [--json] [--fail-on none|fail|borderline] [--version]
"""

from __future__ import annotations

import argparse
import codecs
import json
import math
import os
import re
import statistics
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any

VERSION = "4.0.0"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# ---------------------------------------------------------------------------
# English patterns
# ---------------------------------------------------------------------------

# High-confidence AI hype / weak-verb clichés (all profiles)
GLOSSY_PATTERNS = [
    r"\bdelve\b", r"\btapestry\b", r"\bpivotal\b", r"\bcrucial(ly)?\b",
    r"\bserves? as\b", r"\bstands? as\b", r"\bfunctions? as\b",
    r"\baligning with\b", r"\blines? up with\b",
    r"\btogether,\s+these\b", r"\btakes? the opposite\b",
    r"\bpaints? a\b", r"\bconfirm(s|ing)? room for\b",
    r"\bseamless(ly)?\b", r"\bholistic\b", r"\bmultifaceted\b",
    r"\bleverag(e|es|ed|ing)\b", r"\bharness(es|ed|ing)?\b",
    r"\bunderscor(e|es|ed|ing)\b", r"\bshowcas(e|es|ed|ing)\b",
    r"\bat its core\b", r"\bin today's\b", r"\bevolving landscape\b",
    r"\bpaves? the way\b",
]

# Formal transition signposts: penalized per hit in 'plain', only when clustered in 'formal'
EN_FORMAL_SIGNPOST_PATTERNS = [
    r"\bmoreover\b", r"\bfurthermore\b", r"\bnotably\b",
    r"\bconsequently\b", r"\badditionally\b", r"\bimportantly\b",
]

# General show-off / stiff C2 / GRE vocabulary flagged only in 'plain' (ESL-friendly) mode
PLAIN_C2_WORDS = [
    r"\bmarginally\b", r"\bimpractical\b", r"\bdiverg(e|es|ed|ing)\b",
    r"\bequat(e|es|ed|ing)\b", r"\berod(e|es|ed|ing)\b", r"\btempers?\b",
    r"\bunderperforms?\b", r"\bscrutiny\b", r"\bscrutiniz(e|es|ed|ing)\b",
    r"\boverstatement\b", r"\bapprais(e|es|ed|ing)\b", r"\bcontenders?\b",
    r"\bsolely\b", r"\bwholly\b", r"\balongside\b", r"\bdefensible\b",
    r"\bhurdle\b", r"\bsteeply\b", r"\bdisrupt(s|ed|ing)?\b",
    r"\bobtain(s|ed|ing)?\b", r"\boperates? as\b", r"\bgated behind\b",
    r"\bpleonastic\b", r"\bthereby\b", r"\bhence\b",
    r"\bcorroborat(e|ed|es|ing)\b", r"\bentails?\b", r"\bdiminish(es|ed|ing)?\b",
    r"\bspecifically,", r"\bmeanwhile,", r"\bby contrast,",
]

EN_FALSE_CONTRAST_RE = re.compile(
    r"\bnot\s+(?:just|only|merely)\b[^.?!]{1,120}\bbut\s+(?:also\s+)?\b|"
    r"\b(?:is\s+not|isn't)\s+(?:just|only|merely)\b[^.?!]{1,80}[;,]\s*(?:it's|it\s+is)\b|"
    r"\bit's\s+not\s+[^.,?!]{1,40},\s+it's\s+|"
    r"\bis\s+not\s+(?:just|only|merely)\s+[^.,?!]{1,40},\s+but\s+|"
    r"\bfar\s+from\s+being\s+(?:merely|simply|just)\b[^.?!]{1,90},|"
    r"\brather\s+than\s+(?:merely|simply)\s+[^.,?!]{1,60},\s+[^.?!]{1,60}\b(?:represents?|embodies?|reflects?|signals?)\b|"
    r"\bmore\s+than\s+(?:a\s+)?(?:mere|simple)\s+[^.,?!]{1,40},\s+[^.?!]{1,60}\b(?:embodies?|represents?|reflects?)\b",
    re.I,
)

EN_CUE_COLON_RE = re.compile(
    r"\b(?:the\s+(?:key|core|main|real)\s+(?:point|takeaway|issue|problem|lesson|reason)\s+is|"
    r"in\s+short|put\s+simply|the\s+answer\s+is)\s*:",
    re.I,
)

# Section-aware Limitations & Bibliography heading detectors
LIMITATIONS_HEADING_RE = re.compile(r"limitation|threat|future\s+work|caveat|局限|不足|展望|效度", re.I)
BIBLIOGRAPHY_HEADING_RE = re.compile(
    r"^(?:references?|bibliography|works?\s+cited|reference\s+list|literature\s+cited|参考文献|參考文獻|引用文献|引用文獻)\s*$",
    re.I,
)

EN_DEFENSIVE_ALWAYS_RE = re.compile(
    r"\b(?:while\s+preliminary|although\s+preliminary|unfortunately\s+limited|"
    r"unfortunately,\s+(?:our|this|the|these|it)|does\s+not\s+claim\s+to|do\s+not\s+claim\s+to|"
    r"does\s+not\s+intend\s+to|do\s+not\s+intend\s+to|not\s+intended\s+to\s+replace|"
    r"we\s+merely|merely\s+explores?|tentatively|to\s+some\s+extent|in\s+some\s+sense|"
    r"under\s+certain\s+conditions|may\s+potentially|could\s+possibly|"
    r"it\s+must\s+be\s+acknowledged|it\s+should\s+be\s+noted\s+that)\b",
    re.I,
)

EN_LIMITATION_BLEED_RE = re.compile(
    r"\b(?:further\s+(?:research|study|investigation|work)\s+is\s+(?:needed|required)|"
    r"remains?\s+to\s+be\s+seen|despite\s+these\s+limitations)\b",
    re.I,
)

STRICT_ING_TAIL_RE = re.compile(
    r",\s+(reaching|finding|showing|confirming|supporting|reflecting|matching|edging|scoring|"
    r"averaging|holding|sustaining|narrowing|conflicting|limiting|leaving|creating|triggering|resulting|"
    r"causing|forcing|enabling|allowing|providing|offering|placing|locking|pairing|combining|separating|"
    r"distinguishing|citing|noting|warning|suggesting|indicating|demonstrating|highlighting|underscoring|"
    r"ensuring|maintaining|achieving|yielding|producing|generating|improving|reducing|increasing|raising|"
    r"lowering|pushing|dragging|dropping|taking|giving|adding|turning)\b"
)

# English weak-verb / nominalization shells (penalized when clustered in plain/narrative; Review-Only in formal)
EN_WEAK_VERB_SHELL_RE = re.compile(
    r"\b(?:perform(?:s|ed|ing)?|conduct(?:s|ed|ing)?)\s+an?\s+"
    r"(?:analysis|evaluation|assessment|review|investigation|examination)\s+of\b|"
    r"\b(?:make(?:s)?|made)\s+a\s+(?:decision|determination|modification|adjustment)\b|"
    r"\bdue\s+to\s+the\s+fact\s+that\b|\bin\s+order\s+to\b",
    re.I,
)

# English narrative & dialogue diagnostics (strictly scoped to --profile narrative; zero academic leakage)
EN_NARRATIVE_CONTRAST_RE = re.compile(
    r"\b(?:did\s+not|didn't)\s+(?:immediately|rush\s+to)\b[^.?!]{0,60}[,;]\s*instead\b|"
    r"\bfirst\s+(?:instinct|reaction)\s+(?:was\s+not|wasn't)\b",
    re.I,
)

EN_MICRO_ACTION_RE = re.compile(
    r"\blet\s+out\s+a\s+breath\s+(?:he|she|they)\s+(?:didn't|did\s+not)\s+know\b|"
    r"\beyes?\s+widened\b|\bjaw\s+clenched\b|\bswallowed\s+hard\b|"
    r"\bknuckles?\s+(?:turned|went)\s+white\b|\bsmile\s+tugged\s+at\b|"
    r"\bair\s+(?:felt|grew|turned)\s+(?:thick|heavy)\b|\bsilence\s+stretched\b",
    re.I,
)

EN_MENTAL_RESTATE_RE = re.compile(
    r"\bcouldn't\s+shake\s+the\s+feeling\b|"
    r"\ba\s+wave\s+of\s+[a-z]+\s+washed\s+over\b|"
    r"\b(?:he|she)\s+(?:knew|realized|understood)\s+(?:that\s+)?(?:he|she|it|this)\b",
    re.I,
)

# Review-only unattributed claim locator (0 hard penalty; reminds editor never to drop attribution into bare fact)
EN_UNATTRIBUTED_CLAIM_RE = re.compile(
    r"\b(?:many\s+studies|previous\s+studies|several\s+studies|research|experts|scholars)\s+"
    r"(?:show|shows|suggest|suggests|argue|argues|indicate|indicates|claim|claims)\b",
    re.I,
)
EN_INLINE_CITE_RE = re.compile(r"\([^)]*(?:19|20)\d{2}[^)]*\)|\[\^?\d+\]")

# Review-only second-order "de-slopped polish sheen" locator (0 hard penalty)
EN_SECOND_ORDER_SHEEN_RE = re.compile(
    r"\bresists?\s+reduction\s+to\b|"
    r"\bholds?\b[^.?!]{1,60}\bin\s+unresolved\s+tension\s+with\b|"
    r"\bsettles?\s+cleanly\s+on\s+neither\s+side\b|"
    r"\bwithholds?\s+any\s+straightforward\b|"
    r"\beclipses?\s+(?:his|her|their|its)\s+personhood\b",
    re.I,
)

# Student-profile anti-abstract-digest, RLHF-framing & anti-gaming patterns
EN_STUDENT_JARGON_RE = re.compile(
    r"\b(?:randomized\s+controlled\s+trials?|cluster-randomized|intent-to-treat|"
    r"difference-in-differences|regression\s+discontinuity|"
    r"marginally\s+significant|null\s+(?:results?|or\s+negative|effects?)|"
    r"correlational\s+studies|value\s+added|carries\s+(?:clear|serious|significant|real)\s+risks?|"
    r"gives?\s+way\s+to|strips?\s+[A-Z][a-z]+\s+of|traces?\s+(?:this|that|her|his|their)\s+[a-z]+\s+moving|"
    r"(?:historians|scholars|researchers|critics)\s+debate\s+whether|"
    r"this\s+(?:essay|paper|piece|response)\s+(?:evaluates|examines|explores|analyzes|analyses|discusses|considers))\b",
    re.I,
)
EN_STUDENT_OPENER_TICS_RE = re.compile(
    r"(?:^|[.!?]\s+)(?:Beyond\s+[^,.\n]{3,35},|By\s+contrast,|Even\s+so,|Notably,)"
)
EN_STUDENT_BIGRAM_STOP = frozenset({
    "the", "a", "an", "of", "to", "in", "and", "for", "on", "with", "as", "by", "at", "from",
    "that", "this", "is", "are", "was", "were", "be", "been", "being", "it", "its", "or",
    "but", "not", "they", "their", "them", "who", "which", "when", "if", "once", "than",
    "into", "over", "about", "more", "also", "only", "can", "will", "would", "should",
    "could", "have", "has", "had", "do", "does", "did", "no", "so", "such", "all", "both",
    "each", "other", "some", "many", "most", "much", "very", "there", "these", "those",
})
EN_COUNTERFACTUAL_CLICHE_RE = re.compile(
    r"\bwithout\b[^.?!]{2,65}\bwould\s+not\s+have\b",
    re.I,
)
EN_RLHF_ORDINAL_OPENER_RE = re.compile(
    r"(?:^|[.!?]\s+)(?:The\s+first\s+(?:limit|step|problem|reason|issue|concern)\s+is|"
    r"A\s+second\s+(?:limit|study|problem|issue)\s+(?:is|confirms|shows)|"
    r"The\s+second\s+(?:limit|problem|issue)\s+is)\b"
)
EN_P4_CLOSER_CLICHE_RE = re.compile(
    r"\b(?:at\s+the\s+exact\s+(?:point|moment)\s+where|"
    r"is\s+not\s+a\s+sign\s+that|"
    r"pair\s+[^.]{1,35}\s+with\s+[^.]{1,45}\s+so\s+that)\b",
    re.I,
)
EN_DOUBLE_REL_WHO_RE = re.compile(r"\bwho\b[^.!?]{15,}\band\s+who\b", re.I)
EN_LATINATE_NOUN_RE = re.compile(r"(?:tion|sion|ment|ity|ance|ence|ism|ive|ical|logy)$")
EN_HKDSE_LINK_RE = re.compile(
    r"\b(?:this\s+can\s+be\s+seen\s+in|in\s+this\s+study|in\s+this\s+same\s+study|"
    r"this\s+result\s+shows|this\s+shows\s+that)\b",
    re.I,
)
EN_STUDENT_INLINE_TICS_RE = re.compile(
    r"\b(?:this\s+[a-z]+\s+(?:matters|confirms|highlights|underscores|reveals|illustrates|leaves)|"
    r"despite\s+(?:these|those|such)\s+[a-z]+|"
    r"on\s+a\s+(?:personal|individual|societal)\s+level|for\s+society\s+as\s+a\s+whole|"
    r"in\s+an?\s+(?:systematic\s+)?(?:analysis|study)\s+of\s+(?:more\s+than\s+|over\s+)?\d+\s+(?:million|thousand)|"
    r"was\s+only\s+a\s+trigger|broken\s+from\s+within|responded\s+to\s+both|"
    r"allows?\s+[A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+)?\s+to\s+protect\b|"
    r"practical\s+and\s+meaningful|would\s+be\s+glad\s+to\s+provide|"
    r"thank\s+you\s+for\s+considering\s+this|barely\s+moved|risks?\s+undoing)\b",
    re.I,
)

EN_AGREEING_WHILE_STATS_RE = re.compile(
    r"\b\d+(?:\.\d+)?%\b[^.?!]{3,85},\s+while\s+\d+(?:\.\d+)?%\s+(?:of\s+[a-z]+\s+)?"
    r"(?:reported|said|mentioned|stated|wanted|became|showed|agreed|felt)\b",
    re.I,
)
EN_GAMING_PASSIVE_STAT_RE = re.compile(
    r"\b(?:lower|higher|faster|slower|greater|fewer|more|less)\s+[a-z]+(?:\s+[a-z]+){0,2}\s+"
    r"(?:was|were)\s+(?:reported|found|seen|experienced|noted)\s+by\s+\d+",
    re.I,
)
EN_STUDENT_BRIDGE_STUB_RE = re.compile(
    r"^[A-Z][a-z]+(?:\s+[a-z]+){0,3}\s+(?:confirms?|confirmed|illustrates?|demonstrates?|proves?|reveals?|matters?)\s+(?:this|that|these|the)\b"
)
EN_STUDENT_SHOULD_TRIAD_RE = re.compile(
    r"\bshould\s+[a-z]+\b[^.?!]{3,95},\s*[a-z]+\b[^.?!]{3,95},?\s+and\s+"
    r"(?:avoid|keep|ensure|maintain|track|limit|focus|test|use|build|provide|stop|delay)\b",
    re.I,
)

# Requires explicit wrap-up adverb OR moralizing/verdict verb so plain empirical closers
# ('These results show that latency fell by 14%.') are NEVER falsely penalized.
WRAPUP_CLOSER_RE = re.compile(
    r"^(?:(?:Overall|Ultimately|Together|In\s+summary|Taken\s+together),?\s+"
    r"(?:this|these|that|those)\s+"
    r"(?:findings?|results?|gap|evidence|studies?|limits?|trade-offs?|numbers?)\s+"
    r"(?:support|supports|justify|justifies|confirm|confirms|highlight|highlights|show|shows|"
    r"demonstrate|demonstrates|suggest|suggests|underscore|underscores|point|points|indicate|indicates)\b|"
    r"(?:This|These|That|Those)\s+"
    r"(?:findings?|results?|gap|evidence|studies?|limits?|trade-offs?|numbers?)\s+"
    r"(?:justify|justifies|highlight|highlights|underscore|underscores|"
    r"(?:support|supports|confirm|confirms|demonstrate|demonstrates|show|shows)\s+"
    r"(?:the\s+(?:importance|need|value|significance)|wider\s+adoption|why\b)))",
    re.I,
)

ORDINAL_OPENER_RE = re.compile(r"^(?:First|Second|Third|Fourth|Fifth|Sixth),?\s+", re.I)

FRONTED_ING_RE = re.compile(
    r"^(?:(?:Automatically|Directly|Carefully|Specifically|Simply)\s+)?([A-Z][a-z]{3,}ing)\b"
)

FRONTED_ING_EXCLUDE = {
    "Nothing", "Everything", "Something", "Anything", "During", "Using", "Being",
    "Having", "Standing", "Training", "Testing", "Learning", "Building", "Morning",
    "Warning", "Meaning", "Caching", "Routing", "Logging", "Sampling", "Timing",
    "Scaling", "Funding", "Finding", "Setting", "Feeling", "Lighting", "Writing",
    "Reading", "Coding", "Mapping", "Working", "Running", "According", "Regarding",
    "Considering", "Following", "Including", "Concerning", "Assuming", "Doubling",
}

# Inflection-aware synonym cycling groups
EN_SYN_GROUPS: list[tuple[tuple[str, re.Pattern[str]], ...]] = [
    (
        ("engine", re.compile(r"\bengines?\b")),
        ("framework", re.compile(r"\bframeworks?\b")),
        ("pipeline", re.compile(r"\bpipelines?\b")),
        ("runtime", re.compile(r"\bruntimes?\b")),
        ("architecture", re.compile(r"\barchitectures?\b")),
        ("platform", re.compile(r"\bplatforms?\b")),
    ),
    (
        ("show", re.compile(r"\bshow(?:s|ed|n|ing)?\b")),
        ("demonstrate", re.compile(r"\bdemonstrat(?:e|es|ed|ing)\b")),
        ("reveal", re.compile(r"\breveal(?:s|ed|ing)?\b")),
        ("indicate", re.compile(r"\bindicat(?:e|es|ed|ing)\b")),
        ("highlight", re.compile(r"\bhighlight(?:s|ed|ing)?\b")),
        ("establish", re.compile(r"\bestablish(?:es|ed|ing)?\b")),
    ),
    (
        ("improve", re.compile(r"\bimprov(?:e|es|ed|ing)\b")),
        ("enhance", re.compile(r"\benhanc(?:e|es|ed|ing)\b")),
        ("boost", re.compile(r"\bboost(?:s|ed|ing)?\b")),
        ("elevate", re.compile(r"\belevat(?:e|es|ed|ing)\b")),
        ("optimize", re.compile(r"\boptimi[sz](?:e|es|ed|ing)\b")),
    ),
    (
        ("limitation", re.compile(r"\blimitations?\b")),
        ("constraint", re.compile(r"\bconstraints?\b")),
        ("drawback", re.compile(r"\bdrawbacks?\b")),
        ("weakness", re.compile(r"\bweakness(?:es)?\b")),
        ("shortcoming", re.compile(r"\bshortcomings?\b")),
        ("bottleneck", re.compile(r"\bbottlenecks?\b")),
    ),
    (
        ("method", re.compile(r"\bmethods?\b")),
        ("approach", re.compile(r"\bapproach(?:es)?\b")),
        ("technique", re.compile(r"\btechniques?\b")),
        ("strategy", re.compile(r"\bstrateg(?:y|ies)\b")),
        ("mechanism", re.compile(r"\bmechanisms?\b")),
        ("procedure", re.compile(r"\bprocedures?\b")),
    ),
    (
        ("evaluate", re.compile(r"\bevaluat(?:e|es|ed|ing)\b")),
        ("assess", re.compile(r"\bassess(?:es|ed|ing)?\b")),
        ("audit", re.compile(r"\baudit(?:s|ed|ing)?\b")),
        ("examine", re.compile(r"\bexamin(?:e|es|ed|ing)\b")),
        ("appraise", re.compile(r"\bapprais(?:e|es|ed|ing)\b")),
        ("scrutinize", re.compile(r"\bscrutiniz(?:e|es|ed|ing)\b")),
        ("inspect", re.compile(r"\binspect(?:s|ed|ing)?\b")),
    ),
]

# ---------------------------------------------------------------------------
# Chinese patterns (Simplified & Traditional, General + Academic)
# ---------------------------------------------------------------------------

ZH_FALSE_CONTRAST_RE = re.compile(
    r"(?:不是|并非|並非|不在于|不在於|与其说|與其說|不仅|不僅|表面上?|看似)"
    r"[^，。！？；\n]{1,24}[，,]?\s*(?:而是|而在于|而在於|不如说|不如說|更是|实际上?|實際上?|实则|實則)"
)

# Excludes normal list lead-ins such as '原因如下：' per docs
ZH_CUE_COLON_RE = re.compile(
    r"(?:一句话(?:总结|说)|一句話(?:總結|說)|核心(?:是|在于|在於)|关键(?:是|在于|在於)|"
    r"關鍵(?:是|在於)|残酷的现实是|殘酷的現實是|本质(?:是|上)|本質(?:是|上)|结论是|結論是)[：:]"
)

ZH_GRAND_OPEN_CLOSE_RE = re.compile(
    r"随着[^，。！？\n]{1,22}(?:不断发展|快速发[展达]|持续演进|浪潮)|"
    r"隨著[^，。！？\n]{1,22}(?:不斷發展|快速發[展達]|持續演進|浪潮)|"
    r"在当今[^，。！？\n]{1,20}时代背景下|在當今[^，。！？\n]{1,20}時代背景下|"
    r"围绕[^，。！？\n]{1,22}[，,]国内外学者开展了大量(?:探索|研究)|"
    r"圍繞[^，。！？\n]{1,22}[，,]國內外學者開展了大量(?:探索|研究)|"
    r"在信息爆炸的今天|在資訊爆炸的今天|不可或缺的一部分|"
    r"综上所述|綜上所述|未来可期|未來可期|让我们拭目以待|讓我們拭目以待|"
    r"既是机遇[，,]也是挑战|既是機遇[，,]也是挑戰|任重道远|任重道遠|"
    r"必将迎来更加美好的明天|必將迎來更加美好的明天"
)

# Require intensifier or stock hype so ordinary causal '，说明……' is NOT penalized
ZH_ELEVATION_TAIL_RE = re.compile(
    r"[，,]\s*(?:(?:进一步|進一步|充分|深刻|有力)(?:彰显了|彰顯了|体现了|體現了|说明了|說明了|凸显了|凸顯了)|"
    r"(?:为[^，。！？\n]{0,14})?(?:注入了新的活力|奠定了坚实基础|奠定了堅實基礎|开启了新篇章|開啟了新篇章))"
)

# 3-step causal slides (Chinese academic)
ZH_CAUSAL_SLIDE_RE = re.compile(
    r"(?:通过|透過|借助|依托|依託)[^。！？\n]{2,36}[，,]\s*(?:从而|從而|进而|進而|有效)[^。！？\n]{2,36}[，,]\s*(?:进而|進而|从而|從而|实现|實現|提升|推动|推動|促进|促進)|"
    r"(?:不仅|不僅)[^。！？\n]{2,28}[，,]\s*(?:而且|并且|並且|还|還)[^。！？\n]{2,28}[，,]\s*(?:从而|從而|进而|進而)|"
    r"在[^，。！？\n]{2,22}(?:的基础上|的基礎上)[，,]\s*(?:结合|結合|通过|透過)[^，。！？\n]{2,28}[，,]\s*(?:有效|显著|顯著|进一步|進一步)"
)

# Chinese academic boilerplate shells (matches conjoined items independently)
ZH_ACADEMIC_SHELL_RE = re.compile(
    r"呈现出[^，。！？\n]{1,18}(?:趋势|态势|格局|特征)|呈現出[^，。！？\n]{1,18}(?:趨勢|態勢|格局|特徵)|"
    r"具有(?:极其|極其|十分|非常)?深远的意义|具有(?:極其|十分|非常)?深遠的意義|"
    r"发挥着不可替代的作用|發揮著不可替代的作用|"
    r"有机统一|有機統一|深度融合|协同发展|協同發展|"
    r"提供了有力支撑|提供了有力支撐|提供了理论依据|提供了理論依據|提供了实践路径|提供了實踐路徑|"
    r"亟待(?:进一步|進一步)?完善|面临着严峻的挑战|面臨著嚴峻的挑戰|"
    r"在很大程度上(?:促进了|促進了|提升了|制约了|制約了)|"
    r"(?:显著|顯著)提升了[^，。！？\n]{0,14}(?:的)?(?:效能|效率|性能)"
)

# Literature review roll-call: supports Author (2022), GB/T 7714 Author[1], and Markdown footnotes Author[^1]
ZH_LIT_ROLLCALL_RE = re.compile(
    r"(?:[\u4e00-\u9fff]{2,4}(?:等)?|[A-Z][a-z]+(?:\s+et\s+al\.)?)\s*"
    r"(?:[（(](?:19|20)\d{2}[）)]|\[\^?\d+(?:[,\-–]\d+)*\])\s*"
    r"(?:研究|指出|认为|認為|探讨|探討|分析|提出|发现|發現|考察|验证|驗證)(?:了)?"
)

ZH_ORDINAL_OPENER_RE = re.compile(r"^(?:首先|其次|再次|最后|最後|第一|第二|第三|第四)[，,、\s]")

ZH_SUBJECT_LOCK_RE = re.compile(
    r"^(?:本文|本研究|该模型|該模型|该方法|該方法|该系统|該系統|该算法|該演算法|实验结果|實驗結果|研究结果|研究結果)"
)

ZH_BUZZWORDS = [
    "赋能", "賦能", "抓手", "闭环", "閉環", "底层逻辑", "底層邏輯",
    "全链路", "全鏈路", "颗粒度", "顆粒度", "全方位", "多维度", "多維度",
    "至关重要", "至關重要", "举足轻重", "舉足輕重", "深入剖析",
    "深入探讨", "深入探討", "一站式", "重塑", "助力",
]

ZH_SIGNPOSTS = [
    "值得注意的是", "值得一提的是", "需要指出的是",
    "与此同时", "與此同時", "不仅如此", "不僅如此",
    "由此可见", "由此可見", "不难发现", "不難發現",
    "不可否认", "不可否認", "毋庸置疑",
]

ZH_BUZZWORD_RE = re.compile("|".join(re.escape(w) for w in ZH_BUZZWORDS))
ZH_SIGNPOST_RE = re.compile("|".join(re.escape(w) for w in ZH_SIGNPOSTS))
ZH_HALFWIDTH_PUNCT_RE = re.compile(r"[\u4e00-\u9fff][,;?!](?=[\u4e00-\u9fffA-Za-z0-9\s]|$)")

ZH_DEFENSIVE_ALWAYS_RE = re.compile(
    r"本文并非试图|本文並非試圖|无意取代|無意取代|并不声称|並不聲稱|"
    r"(?:尽管|雖然|虽然)(?:本|该|該)(?:研究|文|实验|實驗)存在|"
    r"存在[^，。！？\n]{0,20}诸多不足|存在[^，。！？\n]{0,20}諸多不足|"
    r"遗憾的是|遺憾的是|仅在一定程度上|僅在一定程度上|在某种程度上|在某種程度上|"
    r"尚不能完全排除|仅供参考|僅供參考|视实际情况而定|視實際情況而定|"
    r"粗略观察|粗略觀察|一定范围内可能|一定範圍內可能|"
    r"或许可能|或許可能|也许可能|也許可能|似乎在一定程度"
)

ZH_LIMITATION_BLEED_RE = re.compile(
    r"有待进一步验证|有待進一步驗證|仍有待后续|仍有待後續|存在一定的?局限性"
)

# Chinese paragraph-end moralizing / takeaway wrap-up closers (checked ONLY on last sentence of >=3-sent paras)
# Requires a hype/moralizing intensifier or stock wrap-up frame so plain causal '这表明/这说明' in empirical prose is NEVER falsely penalized.
ZH_WRAPUP_CLOSER_RE = re.compile(
    r"^(?:(?:这|這)(?:一点|一點|些|种|種)?(?:清楚|充分|有力|明确|明確|深刻|正好)(?:地)?(?:说明|說明|表明|证明|證明|印证|印證|体现|體現)|"
    r"[^，。！？\n]{1,10}的(?:经历|經歷|案例|实践|實踐|例子|经验|經驗)(?:清楚|充分|有力|深刻)?(?:说明|說明|表明|证明|證明|印证|印證)|"
    r"(?:由此可见|由此可見|综上所述|綜上所述|总而言之|總而言之|凡此皆见|凡此皆見)[，,]?[^。！？\n]{0,36}(?:不可或缺|深远意义|深遠意義|重要意义|重要意義|深远影响|深遠影響|关键作用|關鍵作用|宽广|寬廣)|"
    r"(?:可见|可見)[，,]?(?:单靠|單靠|仅仅|僅僅|单纯|單純)[^。！？\n]{2,26}(?:未必|并不一定|並不一定|难以|難以))"
)

# Patronizing quote-translation glosses (academic profile only; narrow to explicit '意思是' / '即在' so legitimate concept definitions like '即指/换句话说' in general/policy/science writing are never falsely penalized)
ZH_GLOSS_EXPLAINER_RE = re.compile(
    r"[」”](?:\[\^?\d+(?:[,\-–]\d+)*\])?[，,]\s*(?:意思是|意思[是]?|即在)"
)

# Review-only: anonymous strawman paragraph opener (0 hard score penalty)
ZH_STRAWMAN_OPENER_RE = re.compile(
    r"^(?:不少人|很多人|许多人|許多人|人们常|人們常|大众普遍|大眾普遍|世人常)"
    r"(?:谈起|談起|说起|說起|认为|認為|以为|以為|往往)"
)

# Chinese narrative & dialogue diagnostics (strictly scoped to --profile narrative; zero academic contamination)
ZH_NARRATIVE_CONTRAST_RE = re.compile(
    r"(?:没有立刻|沒有立刻|并没有立刻|並沒有立刻|没有急着|沒有急著|并没有急着|並沒有急著)"
    r"[^，。！？\n]{0,24}[，,]?\s*而是|"
    r"第一反应不是|第一反應不是"
)

ZH_MICRO_ACTION_RE = re.compile(
    r"喉结(?:微微|轻轻)?(?:动了动|滚动|上下滚动)|喉結(?:微微|輕輕)?(?:動了動|滾動|上下滾動)|"
    r"指尖(?:微微|轻轻|輕輕)?(?:蜷起|发白|發白|收紧|收緊)|"
    r"抿了抿(?:嘴|唇)|"
    r"瞳孔(?:骤然|驟然|猛地|微微)?(?:一缩|一縮|收缩|收縮)|"
    r"呼吸(?:微微|猛地)?一滞|呼吸(?:微微|猛地)?一滯|"
    r"缓缓移开视线|緩緩移開視線|"
    r"嘴角勾起一抹|空气仿佛凝固|空氣彷彿凝固|"
    r"昏黄的灯影|昏黃的燈影"
)

ZH_MENTAL_RESTATE_RE = re.compile(
    r"(?:他|她)(?:心里|心裡)?(?:知道|明白|意识到|意識到)(?:自己)?|"
    r"心中涌起一阵|心中湧起一陣|一种难以言喻的|一種難以言喻的"
)

# Disyllabic weak-verb shells (penalized when clustered in general/narrative; Review-Only in academic)
ZH_WEAK_VERB_SHELL_RE = re.compile(
    r"(?:进行|進行)(?:讨论|討論|分析|测试|測試|评估|評估|优化|優化|处理|處理|说明|說明|修改|调整|調整|梳理|沟通|溝通)|"
    r"(?:加以)(?:说明|說明|改进|改進|分析|处理|處理|完善|解决|解決)|"
    r"(?:予以)(?:处理|處理|解决|解決|回应|回應|说明|說明|调整|調整)|"
    r"(?:作出|做出)(?:决定|決定|调整|調整|回应|回應|判断|判斷|贡献|貢獻)"
)

# Explicit conjunctions for Review-Only parataxis density check (0 hard score penalty)
ZH_CONJUNCTION_RE = re.compile(r"以及|并且|並且|同时|同時|此外|因此|然而|而且|但是|(?<=[\u4e00-\u9fff])和(?=[\u4e00-\u9fff])")

# Chinese same-paragraph synonym cycling groups (>=3 distinct concepts in one paragraph)
ZH_SYN_GROUPS: list[tuple[tuple[str, re.Pattern[str]], ...]] = [
    (
        ("公司", re.compile(r"公司")),
        ("企业", re.compile(r"企业|企業")),
        ("机构", re.compile(r"机构|機構")),
        ("实体", re.compile(r"实体|實體")),
    ),
    (
        ("提升", re.compile(r"提升")),
        ("提高", re.compile(r"提高")),
        ("增强", re.compile(r"增强|增強")),
        ("改善", re.compile(r"改善")),
        ("优化", re.compile(r"优化|優化")),
    ),
    (
        ("表明", re.compile(r"表明")),
        ("显示", re.compile(r"显示|顯示")),
        ("揭示", re.compile(r"揭示")),
        ("反映", re.compile(r"反映")),
        ("凸显", re.compile(r"凸显|凸顯")),
    ),
    (
        ("局限", re.compile(r"局限")),
        ("不足", re.compile(r"不足")),
        ("短板", re.compile(r"短板")),
        ("瓶颈", re.compile(r"瓶颈|瓶頸")),
        ("制约", re.compile(r"制约|制約")),
    ),
    (
        ("系统", re.compile(r"系统|系統")),
        ("平台", re.compile(r"平台")),
        ("架构", re.compile(r"架构|架構")),
        ("引擎", re.compile(r"引擎")),
        ("框架", re.compile(r"框架")),
    ),
]

# Review-only Chinese unattributed claim locator (0 hard penalty)
ZH_UNATTRIBUTED_CLAIM_RE = re.compile(
    r"(?:研究表明|研究显示|研究顯示|有研究指出|专家认为|專家認為|业内人士指出|業內人士指出|学者指出|學者指出)"
)
ZH_INLINE_CITE_RE = re.compile(r"[（(](?:[^）)\n]{0,20})?(?:19|20)\d{2}[）)]|\[\^?\d+\]")

# Review-only Chinese second-order "de-slopped polish sheen" locator (0 hard penalty)
ZH_SECOND_ORDER_SHEEN_RE = re.compile(
    r"(?:反倒|反而)成[为了爲了][^，。！？]{1,12}(?:明证|明證|注脚|註腳|写照|寫照)|"
    r"(?:也就)?更?(?:无处可藏|無處可藏|无所遁形|無所遁形)|"
    r"不应将[^，。！？]{1,14}视作唯一出路|不應將[^，。！？]{1,14}視作唯一出路|"
    r"承接[^，。！？]{1,12}(?:改善)?需求|"
    r"唯有[^，。！？]{2,28}才能真正"
)

# Review-only narrative cue counters (0 hard score penalty; never penalized as blacklists)
ZH_NARRATIVE_CUE_PATTERNS: dict[str, re.Pattern[str]] = {
    "忽然/突然": re.compile(r"忽然|突然"),
    "于是/因此/随后": re.compile(r"于是|於是|因此|随后|隨後"),
    "至少": re.compile(r"至少"),
}

ZH_PARA_LEAD_TRIM_RE = re.compile(
    r"^[\s\u3000‘’“”\"'「」『』《》〈〉【】\[\]（）()—…·，。！？!?：:；;、]+"
)

BOM_ENCODINGS: tuple[tuple[bytes, str], ...] = (
    (codecs.BOM_UTF32_LE, "utf-32-le"),
    (codecs.BOM_UTF32_BE, "utf-32-be"),
    (codecs.BOM_UTF8, "utf-8-sig"),
    (codecs.BOM_UTF16_LE, "utf-16-le"),
    (codecs.BOM_UTF16_BE, "utf-16-be"),
)

BATCH_SUPPORTED_SUFFIXES = {".md", ".txt"}
BATCH_SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv"}

# ---------------------------------------------------------------------------
# Shared IO, formatting & Markdown parsing helpers
# ---------------------------------------------------------------------------


def _reject_abnormal_nuls(text: str, path: str) -> None:
    nul_count = text.count("\x00")
    if nul_count and nul_count / max(len(text), 1) >= 0.001:
        raise ValueError(f"Abnormal NUL bytes detected in '{path}' (binary file?)")


def read_text_auto(path: str) -> str:
    """Read UTF-8, UTF-8/16/32 BOM, or GB18030 plain-text/Markdown files safely."""
    try:
        raw_bytes = open(path, "rb").read()
    except OSError as exc:
        raise ValueError(f"Cannot read file '{path}': {exc}") from exc

    for bom, encoding in BOM_ENCODINGS:
        if raw_bytes.startswith(bom):
            try:
                text = raw_bytes.decode(encoding)
            except UnicodeDecodeError as exc:
                raise ValueError(f"Failed to decode {encoding} file '{path}': {exc}") from exc
            if text.startswith("\ufeff"):
                text = text[1:]
            _reject_abnormal_nuls(text, path)
            return text

    for encoding in ("utf-8", "gb18030"):
        try:
            text = raw_bytes.decode(encoding)
        except UnicodeDecodeError:
            continue
        _reject_abnormal_nuls(text, path)
        return text

    raise ValueError(
        f"File '{path}' is not valid UTF-8, UTF-16/32 BOM, or GB18030 text"
    )


def display_width(text: str) -> int:
    return sum(2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1 for ch in text)


def pad_display(text: str, width: int) -> str:
    return text + " " * max(0, width - display_width(text))


def safe_mean(vals: list[float | int]) -> float:
    return statistics.mean(vals) if vals else 0.0


def safe_stdev(vals: list[float | int]) -> float:
    return statistics.stdev(vals) if len(vals) >= 2 else 0.0


def safe_cv(vals: list[float | int]) -> float:
    m = safe_mean(vals)
    return (safe_stdev(vals) / m) if (len(vals) >= 2 and m > 0) else 0.0


def safe_pct(part: int, total: int) -> float:
    return (part * 100.0 / total) if total > 0 else 0.0


def shannon_entropy(items: list[str]) -> float:
    if not items:
        return 0.0
    counts = Counter(items)
    n = len(items)
    return -sum((c / n) * math.log2(c / n) for c in counts.values())


def normalized_entropy(items: list[str]) -> float:
    if len(items) <= 1:
        return 1.0 if items else 0.0
    max_h = math.log2(len(items))
    return round(shannon_entropy(items) / max_h, 3) if max_h > 0 else 0.0


def strip_yaml_frontmatter(raw: str) -> tuple[str, int]:
    """Strip leading YAML frontmatter so its closing '---' is not flagged as a setext heading."""
    lines = raw.splitlines()
    if len(lines) >= 3 and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() in ("---", "..."):
                return "\n".join(lines[i + 1 :]), i + 1
    return raw, 0


def _match_fence_open(stripped: str) -> tuple[str, int] | None:
    m = re.match(r"^(`{3,}|~{3,})", stripped)
    return (m.group(1)[0], len(m.group(1))) if m else None


def _is_fence_close(stripped: str, ch: str, length: int) -> bool:
    return bool(re.match(rf"^{re.escape(ch)}{{{length},}}\s*$", stripped))


def find_setext_traps(body: str, line_offset: int) -> list[tuple[int, str]]:
    """Detect '---' directly following a text line without a blank line (ignoring code & math)."""
    traps: list[tuple[int, str]] = []
    lines = body.splitlines()
    fence: tuple[str, int] | None = None
    in_math = False
    for i, line in enumerate(lines):
        s = line.strip()
        if fence is not None:
            if _is_fence_close(s, fence[0], fence[1]):
                fence = None
            continue
        opened = _match_fence_open(s)
        if opened is not None:
            fence = opened
            continue
        if s.startswith("$$"):
            if s == "$$" or s.count("$$") == 1:
                in_math = not in_math
            continue
        if in_math or i == 0:
            continue
        prev = lines[i - 1].strip()
        if s == "---" and prev and not prev.startswith(("|", "#", ">", "---", "```", "~~~", "$$")):
            traps.append((i + 1 + line_offset, prev[:80]))
    return traps


def strip_inline_code_and_math(text: str) -> str:
    """Strip multi-backtick inline code spans and inline LaTeX math (preserving currency like $100)."""
    # Multi-backtick first, then single-backtick
    text = re.sub(r"(`{2,})(.+?)\1", " ", text)
    text = re.sub(r"`[^`\n]+`", " ", text)
    text = re.sub(r"(?<!\$)\$(?!\s)(?!\d+(?:[.,]\d+)?(?:\s*[kKmMbB]|\b))[^$\n]+?(?<!\s)\$(?!\$)", " ", text)
    return text


def clean_markdown_inline(text: str) -> str:
    """Strip images and replace Markdown links [label](url) (with 1-level balanced parens) by label."""
    text = re.sub(r"!\[[^\]]*\]\((?:[^()\s]+|\([^()\s]*\))*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\((?:[^()\s]+|\([^()\s]*\))*\)", r"\1", text)
    return text


CAPTION_LINE_RE = re.compile(r"^\*\*(?:Table|Figure|Fig\.?|表|图|圖)\s*\d+", re.I)
HEADING_LINE_RE = re.compile(r"^(#{1,6})\s+(.*)$")
BULLET_LINE_RE = re.compile(r"^(?:[-*+]|\d+\.)\s+(.*)$")
FOOTNOTE_DEF_RE = re.compile(r"^\[\^[^\]]+\]:")


def detect_single_newline_layout(section: str, is_plain_txt: bool) -> bool:
    """Heuristically detect single-newline paragraph TXT layouts without breaking wrapped Markdown."""
    has_md_structure = bool(
        re.search(r"^(?:#{1,6}\s+|`{3,}|~{3,}|\||\s*[-*+]\s+|\[\^[^\]]+\]:)", section, re.M)
    )
    if has_md_structure and not is_plain_txt:
        return False
    if is_plain_txt and re.search(r"^(?:#{1,6}\s+|`{3,}|~{3,}|\|)", section, re.M):
        return False

    nonempty = [ln.strip() for ln in section.splitlines() if ln.strip()]
    if len(nonempty) < 3:
        return False
    blocks = [b.strip() for b in re.split(r"\n\s*\n+", section) if b.strip()]
    if not (len(blocks) <= 1 or len(blocks) < max(2, len(nonempty) // 3)):
        return False

    para_like = sum(
        1
        for ln in nonempty
        if re.search(r"[。！？!?…」”』」.?!]$", ln)
        or ln.startswith(("\u3000", "“", "「", "『"))
    )
    return (para_like / len(nonempty)) >= 0.5


def extract_paragraphs(
    section: str,
    layout: str = "auto",
    is_plain_txt: bool = False,
) -> list[tuple[str, str, bool, bool]]:
    """
    Line-based Markdown & plain-text parser returning (heading, text, is_bullet, in_limitations).
    Preserves tight headings, wrapped bullet lines, and nested Limitations heading hierarchy,
    supports single-newline plain-text layouts, and skips code fences, HTML comments, display
    math, tables, captions, blockquotes, and footnotes.
    """
    section = re.sub(r"<!--.*?-->", "", section, flags=re.S)
    use_line_paras = (
        layout == "lines"
        or (layout == "auto" and detect_single_newline_layout(section, is_plain_txt=is_plain_txt))
    )
    paragraphs: list[tuple[str, str, bool, bool]] = []

    heading_stack: list[tuple[int, str]] = []
    cur_heading = "(Start)"
    in_limitations = False
    in_bibliography = False

    fence: tuple[str, int] | None = None
    in_math = False
    in_footnote = False

    buf_lines: list[str] = []
    buf_is_bullet = False

    def flush() -> None:
        nonlocal buf_lines, buf_is_bullet
        if buf_lines:
            joined = clean_markdown_inline(re.sub(r"\s+", " ", " ".join(buf_lines)).strip())
            if joined:
                paragraphs.append((cur_heading, joined, buf_is_bullet, in_limitations))
        buf_lines = []
        buf_is_bullet = False

    for raw_line in section.splitlines():
        s = raw_line.strip()

        if fence is not None:
            if _is_fence_close(s, fence[0], fence[1]):
                fence = None
            continue
        opened = _match_fence_open(s)
        if opened is not None:
            flush()
            in_footnote = False
            fence = opened
            continue

        if s.startswith("$$"):
            flush()
            in_footnote = False
            if s == "$$" or s.count("$$") == 1:
                in_math = not in_math
            continue
        if in_math:
            continue

        if not s:
            flush()
            in_footnote = False
            continue

        if in_footnote:
            if raw_line.startswith(("  ", "\t")):
                continue
            in_footnote = False

        if FOOTNOTE_DEF_RE.match(s):
            flush()
            in_footnote = True
            continue

        if s.startswith(">") or s.startswith("|") or s in ("---", "***", "___") or CAPTION_LINE_RE.match(s):
            flush()
            continue

        hm = HEADING_LINE_RE.match(s)
        if hm:
            flush()
            lvl = len(hm.group(1))
            title = hm.group(2).strip()
            while heading_stack and heading_stack[-1][0] >= lvl:
                heading_stack.pop()
            heading_stack.append((lvl, title))
            cur_heading = title
            in_limitations = any(LIMITATIONS_HEADING_RE.search(t) for _, t in heading_stack)
            in_bibliography = any(BIBLIOGRAPHY_HEADING_RE.match(t) for _, t in heading_stack)
            continue

        if in_bibliography:
            continue

        bm = BULLET_LINE_RE.match(s)
        if bm:
            flush()
            buf_is_bullet = True
            buf_lines = [bm.group(1).strip()]
            continue

        # Wrapped continuation line of active bullet or prose paragraph
        if buf_is_bullet:
            buf_lines.append(s)
        elif use_line_paras:
            flush()
            buf_lines = [s]
            flush()
        else:
            buf_lines.append(s)

    flush()
    return paragraphs


def detect_language(text: str) -> str:
    cjk_count = len(re.findall(r"[\u4e00-\u9fff]", text))
    latin_count = len(re.findall(r"[A-Za-z]", text))
    total = cjk_count + latin_count
    if total == 0:
        return "en"
    return "zh" if (cjk_count / total >= 0.25 or (cjk_count >= 40 and cjk_count > latin_count * 0.35)) else "en"


def resolve_profile(lang: str, requested: str) -> str:
    if requested == "narrative":
        return "narrative"
    if lang == "en":
        return requested if requested in ("formal", "student") else "plain"
    return "general" if requested == "general" else "academic"


def compute_mtld(tokens: list[str], threshold: float = 0.72, min_len: int = 10) -> float | None:
    if len(tokens) < min_len * 4:
        return None

    def _factors(seq: list[str]) -> float:
        factors, types, count = 0.0, set(), 0
        for tok in seq:
            count += 1
            types.add(tok)
            if count >= min_len and len(types) / count <= threshold:
                factors += 1.0
                types, count = set(), 0
        if count > 0:
            factors += (1.0 - len(types) / count) / (1.0 - threshold)
        return max(factors, 1e-9)

    return round(len(tokens) / 2.0 * (1.0 / _factors(tokens) + 1.0 / _factors(tokens[::-1])), 1)


# ---------------------------------------------------------------------------
# English Audit
# ---------------------------------------------------------------------------


def split_sentences_en(text: str) -> list[str]:
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return []
    protected = re.sub(
        r"\b(et al|e\.g|i\.e|vs|pp|Fig|Tab|Sec|Eq|Dr|Mr|Ms|Prof|No|Inc|Ltd|U\.S|U\.K)\.",
        r"\1<DOT>",
        cleaned,
    )
    protected = re.sub(r"\b([A-Z])\.\s+(?=[A-Z][a-z])", r"\1<DOT> ", protected)
    parts = re.split(
        r"(?<=[.!?])(?=(?:[\"'”’\)\]]|\[\^?\d+(?:[,\-–]\d+)*\])*\s+[\"'“‘(\*`]?[A-Z0-9])",
        protected,
    )
    sents: list[str] = []
    for p in parts:
        # Match unstripped p so closing quotes/parens/footnotes glued to '.' stay on sents[-1],
        # while opening quotes preceded by whitespace stay on the next sentence.
        m = re.match(r"^((?:[\"'”’\)\]]|\[\^?\d+(?:[,\-–]\d+)*\])+)(?:\s+(.*)|$)", p)
        if m and sents:
            sents[-1] += m.group(1)
            rem = (m.group(2) or "").strip()
            if rem:
                sents.append(rem)
        else:
            st = p.strip()
            if st:
                sents.append(st)
    return [s.replace("<DOT>", ".") for s in sents]


def sent_skeleton_en(sent: str) -> tuple[Any, ...]:
    clean = re.sub(r"\([^)]*\)", "", sent)
    words = re.findall(r"[A-Za-z0-9%°.-]+", clean)
    n_words = len(words)
    commas = clean.count(",")
    has_cite = bool(re.search(r"\([^)]*(?:19|20)\d{2}[^)]*\)|\[\^?\d+(?:[,\-–]\d+)*\]", sent))
    nums = len(re.findall(r"\b\d+(?:\.\d+)?(?:%|°|ms|FPS|MB|GB|cm|m|s|kg)?\b", clean))
    first = words[0].lower() if words else ""
    if first in ("if", "when", "while", "although", "though", "because", "since", "once", "whereas", "unless"):
        opener_cat = "SUBORD"
    elif first in ("however", "yet", "still", "instead", "first", "second", "third", "fourth", "fifth"):
        opener_cat = "DISCOURSE"
    elif first in ("the", "a", "an", "this", "these", "that", "those", "its", "their"):
        opener_cat = "DET_NP"
    elif words and words[0][0].isupper():
        opener_cat = "PROPER_OR_TERM"
    else:
        opener_cat = "OTHER"
    return (opener_cat, min(commas, 3), min(nums, 3), has_cite, n_words // 8)


def is_dialogue_en(text: str) -> bool:
    s = text.strip()
    if not s:
        return False
    if s.startswith(('"', "“")):
        return True
    return bool(re.search(r'["“][^"”\n]{2,}["”]', s))


def audit_english(
    path: str,
    paragraphs: list[tuple[str, str, bool, bool]],
    setext_traps: list[tuple[int, str]],
    profile: str,
    source_texts: list[str] | None = None,
) -> dict[str, Any]:
    all_sents: list[str] = []
    all_word_tokens: list[str] = []
    para_lengths: list[int] = []
    narr_short_12_flags: list[bool] = []
    dialogue_para_count = 0
    flags: list[str] = []

    glossy_hits: list[tuple[int, str, str, str]] = []
    formal_signpost_hits: list[tuple[int, str, str, str]] = []
    plain_c2_hits: list[tuple[int, str, str]] = []
    weak_verb_hits: list[tuple[int, str, str]] = []
    unattributed_claim_hits: list[tuple[int, str, str]] = []
    narrative_contrast_hits: list[tuple[int, str, str]] = []
    micro_action_hits: list[tuple[int, str, str]] = []
    mental_restate_hits: list[tuple[int, str, str]] = []
    false_contrast_hits: list[tuple[int, str, str, str]] = []
    cue_colon_hits: list[tuple[int, str, str, str]] = []
    defensive_hits: list[tuple[int, str, str, str]] = []
    ing_tail_hits: list[tuple[int, str, str, str]] = []
    wrapup_hits: list[tuple[int, str, str]] = []
    ordinal_chain_hits: list[tuple[int, str, str]] = []
    iso3_hits: list[tuple[int, str, str]] = []
    iso2_count = 0
    syn_cycle_hits: list[tuple[int, str, str]] = []
    staccato_hits: list[tuple[int, str, str]] = []
    stat_cannon_hits: list[tuple[int, str, int, int, float]] = []
    fronted_ing_hits: list[tuple[int, str, str]] = []
    fronted_ing_chains: list[tuple[int, str, str]] = []
    thesis_opener_run = 0
    thesis_chain_hits: list[tuple[int, str, str]] = []
    mid_prose_bolds: list[tuple[int, str, str]] = []
    wall_sents: list[tuple[int, str, int, str]] = []
    wall_limit = 55 if profile == "student" else (48 if profile == "formal" else 38)
    second_order_sheen_hits: list[tuple[int, str, str]] = []
    non_cite_parens_all: list[str] = []
    semi_outside = 0
    em_dashes = 0

    ordinal_run = 0
    prev_heading: str | None = None
    joined_plain: list[str] = []
    para_signpost_clusters = 0

    for idx, (heading, p, is_bullet, in_limitations) in enumerate(paragraphs, 1):
        if heading != prev_heading:
            thesis_opener_run = 0
            ordinal_run = 0
            prev_heading = heading

        p_no_code = strip_inline_code_and_math(p)
        clean_p = re.sub(r"[*_]", "", p_no_code)
        joined_plain.append(clean_p)
        words = clean_p.split()
        toks = re.findall(r"[a-z]{2,}", clean_p.lower())
        all_word_tokens.extend(toks)

        if not is_bullet:
            para_lengths.append(len(words))
            is_dial_p = is_dialogue_en(clean_p)
            if is_dial_p:
                dialogue_para_count += 1
            narr_short_12_flags.append(len(words) <= 12 and not is_dial_p)
            if profile == "plain":
                for bm in re.findall(r"\*\*[^*]+\*\*", p_no_code):
                    mid_prose_bolds.append((idx, heading, bm))

        sents = split_sentences_en(p_no_code)
        all_sents.extend(sents)

        if profile != "narrative" and not is_bullet and len(sents) >= 3:
            first_s = sents[0]
            has_cite_or_num = bool(re.search(r"\b(?:19|20)\d{2}\b|no date|Appendix [A-Z]|Section \d|\b\d+", first_s))
            if not has_cite_or_num and len(first_s.split()) <= 20:
                thesis_opener_run += 1
                if thesis_opener_run == 3:
                    thesis_chain_hits.append((idx, heading, first_s[:95]))
            else:
                thesis_opener_run = 0
        elif is_bullet or profile == "narrative":
            thesis_opener_run = 0

        p_no_parens = re.sub(r"\([^)]*\)", "", p_no_code)
        semi_outside += p_no_parens.count(";")
        em_dashes += p_no_code.count("—")

        parens = re.findall(r"\([^)]*\)", p_no_code)
        non_cite = [
            x for x in parens
            if not re.search(
                r"\b(19|20)\d{2}\b|no date|Appendix [A-Z]|Table\s*\d|Fig(?:ure)?\.?\s*\d|Section\s*\d|Eq\.?\s*\d|"
                r"^\([A-Z0-9-]{2,8}\)$|^\(\*?[pnrN]\*?\s*[=≤<>]|^\((?:SD|SE|CI|IQR|df)\s*[=:]",
                x,
                re.I,
            )
        ]
        non_cite_parens_all.extend(non_cite)
        if len(non_cite) >= 3:
            flags.append(f"[P{idx} | {heading}] {len(non_cite)} non-citation parentheticals: {non_cite}")

        if profile != "narrative" and not is_bullet and len(words) >= 60:
            p_no_years = re.sub(r"\([^)]*(?:19|20)\d{2}[^)]*\)", "", clean_p)
            num_toks = re.findall(r"\b\d+(?:\.\d+)?(?:%|°|ms|FPS|MB|GB|cm|m|s|kg)?\b", p_no_years)
            num_rate = len(num_toks) * 100.0 / len(words)
            if num_rate > 12.0 and len(num_toks) >= 12:
                stat_cannon_hits.append((idx, heading, len(num_toks), len(words), round(num_rate, 1)))

        clean_p_lower = clean_p.lower()
        for grp in EN_SYN_GROUPS:
            matched = [label for label, pat in grp if pat.search(clean_p_lower)]
            if len(matched) >= 3:
                syn_cycle_hits.append((idx, heading, "/".join(matched)))

        skels = [sent_skeleton_en(s) for s in sents]
        short_stub_run = 0
        ing_consec_run = 0
        para_signposts = 0

        for s_i, s in enumerate(sents):
            sw = len(re.sub(r"[*_]", "", s).split())
            if sw >= wall_limit and not is_bullet:
                wall_sents.append((idx, heading, sw, s[:95]))
            is_dial_s = profile == "narrative" and is_dialogue_en(s)
            if sw <= 7 and not is_bullet and not is_dial_s:
                short_stub_run += 1
                if short_stub_run >= 2:
                    staccato_hits.append((idx, heading, f"{sents[s_i - 1]} // {s}"))
            else:
                short_stub_run = 0

            for pat in GLOSSY_PATTERNS:
                m = re.search(pat, s, re.I)
                if m:
                    glossy_hits.append((idx, heading, m.group(0), s[:95]))

            for pat in EN_FORMAL_SIGNPOST_PATTERNS:
                m = re.search(pat, s, re.I)
                if m:
                    formal_signpost_hits.append((idx, heading, m.group(0), s[:95]))
                    para_signposts += 1

            for m_wv in EN_WEAK_VERB_SHELL_RE.finditer(s):
                weak_verb_hits.append((idx, heading, m_wv.group(0)))

            if not EN_INLINE_CITE_RE.search(s):
                m_ua = EN_UNATTRIBUTED_CLAIM_RE.search(s)
                if m_ua:
                    unattributed_claim_hits.append((idx, heading, s[:95]))
            for m_so in EN_SECOND_ORDER_SHEEN_RE.finditer(s):
                second_order_sheen_hits.append((idx, heading, m_so.group(0)[:60]))

            if profile == "plain":
                for pat in PLAIN_C2_WORDS:
                    m = re.search(pat, s, re.I)
                    if m:
                        plain_c2_hits.append((idx, heading, m.group(0)))

            m_fc = EN_FALSE_CONTRAST_RE.search(s)
            if m_fc:
                false_contrast_hits.append((idx, heading, m_fc.group(0)[:60], s[:95]))

            if profile == "narrative":
                for m_nc in EN_NARRATIVE_CONTRAST_RE.finditer(s):
                    narrative_contrast_hits.append((idx, heading, m_nc.group(0)[:60]))
                for m_ma in EN_MICRO_ACTION_RE.finditer(s):
                    micro_action_hits.append((idx, heading, m_ma.group(0)))
                for m_mr in EN_MENTAL_RESTATE_RE.finditer(s):
                    mental_restate_hits.append((idx, heading, s[max(0, m_mr.start() - 10) : m_mr.end() + 25]))

            m_cc = EN_CUE_COLON_RE.search(s)
            if m_cc:
                cue_colon_hits.append((idx, heading, m_cc.group(0), s[:95]))

            for m_df in EN_DEFENSIVE_ALWAYS_RE.finditer(s):
                defensive_hits.append((idx, heading, m_df.group(0), s[:95]))
            if not in_limitations:
                for m_lb in EN_LIMITATION_BLEED_RE.finditer(s):
                    defensive_hits.append((idx, heading, f"{m_lb.group(0)} [outside Limitations]", s[:95]))

            m_tail = STRICT_ING_TAIL_RE.search(s)
            if m_tail:
                ing_tail_hits.append((idx, heading, m_tail.group(0), s[:95]))

            m_fi = FRONTED_ING_RE.match(s)
            if m_fi and m_fi.group(1) not in FRONTED_ING_EXCLUDE:
                fronted_ing_hits.append((idx, heading, s[:95]))
                ing_consec_run += 1
                if ing_consec_run == 2:
                    fronted_ing_chains.append((idx, heading, f"{sents[s_i - 1][:45]} // {s[:45]}"))
            else:
                ing_consec_run = 0

            if ORDINAL_OPENER_RE.match(s):
                ordinal_run += 1
                if ordinal_run == 3:
                    ordinal_chain_hits.append((idx, heading, s[:85]))
            elif sw > 6:
                ordinal_run = max(0, ordinal_run - 1) if ordinal_run < 3 else 0

        if para_signposts >= 2:
            para_signpost_clusters += 1

        if sents and not any(ORDINAL_OPENER_RE.match(s) for s in sents):
            ordinal_run = 0

        if not is_bullet and len(sents) >= 3 and WRAPUP_CLOSER_RE.match(sents[-1]):
            wrapup_hits.append((idx, heading, sents[-1][:105]))

        if len(sents) >= 2:
            for k in range(len(skels) - 1):
                if skels[k] == skels[k + 1] and skels[k][4] >= 1:
                    iso2_count += 1
        if len(sents) >= 3:
            for k in range(len(skels) - 2):
                if skels[k] == skels[k + 1] == skels[k + 2] and skels[k][4] >= 1:
                    iso3_hits.append((idx, heading, " / ".join(x[:55] for x in sents[k : k + 3])))

    full_plain = " ".join(joined_plain)
    total_words = len(full_plain.split())
    n_while = len(re.findall(r"\bwhile\b", full_plain, re.I))
    n_whereas = len(re.findall(r"\bwhereas\b", full_plain, re.I))
    n_yet = len(re.findall(r"\byet\b", full_plain, re.I))
    n_but = len(re.findall(r"\bbut\b", full_plain, re.I))
    formal_contrast_warn = (n_while + n_whereas + n_yet) >= 12 and n_but < (n_while + n_whereas + n_yet) / 2

    slens = [len(re.sub(r"[*_]", "", s).split()) for s in all_sents]
    short_n = sum(1 for x in slens if x <= 12)
    med_n = sum(1 for x in slens if 13 <= x <= 25)
    long_n = sum(1 for x in slens if x >= 26)
    over30_n = sum(1 for x in slens if x >= 30)
    consec_deltas = [abs(slens[i] - slens[i - 1]) for i in range(1, len(slens))]
    mtld_val = compute_mtld(all_word_tokens)

    openers: list[str] = []
    for s in all_sents:
        cleaned_s = re.sub(r"^[^A-Za-z0-9]+", "", s)
        parts = cleaned_s.split()
        if parts:
            openers.append(parts[0].lower())
    opener_ent = round(shannon_entropy(openers), 2)
    opener_ent_norm = normalized_entropy(openers)
    top_openers = Counter(openers).most_common(6)

    # Length-scaled caps for long papers
    c2_cap = max(3, round(total_words / 1000))
    ing_cap = max(3, round(total_words / 1000))
    paren_cap = max(12, round(total_words / 250))

    if profile == "plain":
        signpost_penalty = len(formal_signpost_hits) * 2
    elif profile == "student":
        signpost_penalty = 0
    else:
        signpost_penalty = (max(0, len(formal_signpost_hits) - 3) + para_signpost_clusters) * 2

    weak_verb_penalty = max(0, len(weak_verb_hits) - 1) * 2 if profile in ("plain", "narrative") else 0
    en_mental_cap = max(1, round(total_words / 800))
    en_narrative_penalty = (
        len(narrative_contrast_hits) * 3
        + max(0, len(micro_action_hits) - 1) * 2
        + max(0, len(mental_restate_hits) - en_mental_cap) * 2
    ) if profile == "narrative" else 0
    longest_narration_short_run = longest_true_run(narr_short_12_flags)

    # Empirical student-academic cohesion, anti-wallpaper, source-echo & anti-gaming checks
    student_cohesion: dict[str, Any] = {}
    student_cohesion_flags: list[str] = []
    student_cohesion_penalty = 0
    if profile == "student":
        nc_plain = re.sub(r"\([^)]*(?:19|20)\d{2}[^)]*\)", "", full_plain)
        w_nc = re.findall(r"[a-z]+(?:'[a-z]+)?", nc_plain.lower())
        n_nc = len(w_nc)
        nc_no_memo = re.sub(r"(?m)^(?:To|From|Date|Subject|Prepared\s+(?:for|by)|Re)\s*:\s+.*$", "", nc_plain)
        prose_colons = re.sub(r"\([^)]*\)|\b\d{1,2}:\d{2}\b", "", nc_no_memo).count(":")
        if n_nc > 0:
            this_p = round(100.0 * w_nc.count("this") / n_nc, 2)
            this_these_p = round(100.0 * (w_nc.count("this") + w_nc.count("these")) / n_nc, 2)
            of_to_p = round(100.0 * (w_nc.count("of") + w_nc.count("to")) / n_nc, 2)
            which_p = round(100.0 * w_nc.count("which") / n_nc, 2)
            as_p = round(100.0 * w_nc.count("as") / n_nc, 2)
            when_p = round(100.0 * w_nc.count("when") / n_nc, 2)
            though_p = round(100.0 * w_nc.count("though") / n_nc, 2)
            still_init_n = len(re.findall(r"(?:^|[.!?]\s+)Still,\s", nc_plain))
            still_p = round(100.0 * still_init_n / n_nc, 2)
            mattr50_nc = (
                round(statistics.mean(len(set(w_nc[i : i + 50])) / 50.0 for i in range(0, n_nc - 49, 5)), 3)
                if n_nc >= 50
                else round(len(set(w_nc)) / n_nc, 3)
            )
            mattr100_nc = (
                round(statistics.mean(len(set(w_nc[i : i + 100])) / 100.0 for i in range(0, n_nc - 99, 10)), 3)
                if n_nc >= 100
                else round(len(set(w_nc)) / n_nc, 3)
            )
            uq_plain = re.sub(r'"[^"\n]*"|“[^”\n]*”', " ", nc_plain)
            w_uq = re.findall(r"[a-z]+(?:'[a-z]+)?", uq_plain.lower())
            n_uq = max(len(w_uq), 1)
            be_uq_pct = round(
                100.0 * sum(1 for x in w_uq if x in {"is", "are", "was", "were", "be", "been", "being"}) / n_uq,
                2,
            )
            pres_be_uq_pct = round(
                100.0 * sum(1 for x in w_uq if x in {"is", "are"}) / n_uq,
                2,
            )
            modal_uq_pct = round(
                100.0
                * sum(1 for x in w_uq if x in {"can", "cannot", "could", "may", "might", "will", "would", "should", "must"})
                / n_uq,
                2,
            )
            student_cohesion = {
                "this_pct": this_p,
                "this_these_pct": this_these_p,
                "of_to_pct": of_to_p,
                "which_pct": which_p,
                "as_pct": as_p,
                "when_pct": when_p,
                "though_pct": though_p,
                "still_pct": still_p,
                "prose_colons": prose_colons,
                "mattr50_nc": mattr50_nc,
                "mattr100_nc": mattr100_nc,
                "be_uq_pct": be_uq_pct,
                "pres_be_uq_pct": pres_be_uq_pct,
                "modal_uq_pct": modal_uq_pct,
                "repeated_para_nouns": [],
            }
            if n_nc >= 250:
                if when_p > 0.45:
                    student_cohesion_penalty += 4
                    student_cohesion_flags.append(
                        f"Journalistic 'when' overuse ({when_p}% > 0.45%): state claims directly instead of repeated 'When X, Y' frames"
                    )
                if w_nc.count("though") >= 2 and though_p > 0.25:
                    student_cohesion_penalty += 4
                    student_cohesion_flags.append(
                        f"Journalistic 'though / even though' overuse ({though_p}% > 0.25%, {w_nc.count('though')}x): prefer 'Although' or 'However,' in student prose"
                    )
                if still_p > 0.35:
                    student_cohesion_penalty += 4
                    student_cohesion_flags.append(
                        f"Journalistic 'Still,' pivot overuse ({still_p}% > 0.35%): prefer 'However,' or direct transitions"
                    )
                if prose_colons >= 2:
                    student_cohesion_penalty += 3
                    student_cohesion_flags.append(
                        f"Journalistic prose colons ({prose_colons} >= 2): explain with 'because / as / which means that' instead of ':'"
                    )

                # Literature-parade, econometric-jargon, RLHF-framing, source-echo & anti-gaming checks
                all_cites = re.findall(r"\([^)]*(?:19|20)\d{2}[^)]*\)", full_plain)
                cite_rate_100w = round(100.0 * len(all_cites) / max(total_words, 1), 2)
                doc_authors: set[str] = set()
                max_para_authors = 0
                for _, p_raw, is_b, _ in paragraphs:
                    if is_b:
                        continue
                    auth_pairs = re.findall(
                        r"([A-Z][A-Za-zÀ-ÿ-]+)\s+(?:et\s+al\.|and\s+colleagues)|"
                        r"([A-Z][A-Za-zÀ-ÿ-]+)\s*\((?:19|20)\d{2}[a-z]?\)|"
                        r"\(([A-Z][A-Za-zÀ-ÿ&-]+(?:\s+(?:for|of|and|&|[A-Z][A-Za-zÀ-ÿ&-]+)){0,5}),\s*(?:19|20)\d{2}",
                        p_raw,
                    )
                    auth_set = {
                        next(x for x in grp if x)
                        for grp in auth_pairs
                        if any(grp) and next(x for x in grp if x) not in {"In", "At", "By", "On", "From", "After", "Before", "Since", "During", "Although", "Because", "When", "While"}
                    }
                    doc_authors.update(auth_set)
                    max_para_authors = max(max_para_authors, len(auth_set))
                # Body-paragraph concrete grounding check (catches generic numberless/nameless platitude essays like R2_V2;
                # lists exact unanchored body paragraphs as a review advisory without penalizing normal HKDSE human essays)
                body_prose = [
                    (p_num, p_raw)
                    for p_num, (_, p_raw, is_b, _) in enumerate(paragraphs, 1)
                    if not is_b and len(p_raw.split()) >= 40
                ]
                if len(body_prose) >= 3:
                    body_check = body_prose[1:]  # skip Intro
                else:
                    body_check = body_prose
                anchored_body_n = 0
                unanchored_body_labels: list[str] = []
                for p_num, bp in body_check:
                    has_num_q = bool(re.search(r"\b\d+|\"[^\"]+\"|“[^”]+”", bp))
                    bp_sents = split_sentences_en(bp)
                    mid_props = [
                        tok
                        for bs in bp_sents
                        for tok in re.findall(r"[A-Za-z]+", bs)[1:]
                        if tok[0].isupper() and tok not in {"I", "Hong", "Kong", "China", "Chinese", "English", "Western", "Asian"}
                    ]
                    if has_num_q or len(mid_props) >= 1:
                        anchored_body_n += 1
                    else:
                        unanchored_body_labels.append(f"P{p_num}")
                student_cohesion["anchored_body_paras"] = f"{anchored_body_n}/{len(body_check)}"
                student_cohesion["unanchored_body_paras"] = unanchored_body_labels
                if len(body_check) >= 2 and anchored_body_n == 0 and (mattr50_nc > 0.852 or mattr100_nc > 0.752):
                    student_cohesion_penalty += 7
                    student_cohesion_flags.append(
                        f"Zero concrete anchors across {len(body_check)} body paragraphs with dispersed vocabulary: ground every body paragraph in a real policy, institution, historical precedent, or verified figure instead of generic sociological truisms"
                    )
                # Check 'In the past / Decades ago / Two generations ago ... Today, / Nowadays,' nostalgia-card symmetry (0/31 in HKDSE L5 humans!)
                past_present_paras = sum(
                    1
                    for _, p_raw, is_b, _ in paragraphs
                    if not is_b
                    and re.search(r"\b(?:in\s+the\s+past|decades\s+ago|two\s+generations\s+ago|fifty\s+years\s+ago|years\s+ago|in\s+our\s+grandparents'\s+time|older\s+generations)\b", p_raw, re.I)
                    and re.search(r"\b(?:today,|nowadays,|now,\s|young\s+couples\s+today)\b", p_raw, re.I)
                )
                student_cohesion["past_present_cards"] = past_present_paras
                if past_present_paras >= 1:
                    student_cohesion_penalty += 7 if past_present_paras >= 2 else 3
                    student_cohesion_flags.append(
                        f"Symmetrical 'Past vs Present' nostalgia card ({past_present_paras} paragraph pairs 'In the past/Decades ago' with 'Today,/Nowadays,'): explain present mechanisms directly without 'In the past... Today,...' contrast templates"
                    )
                substantive_paras = [pl for pl in para_lengths if pl >= 10]
                para_cv_val = round(safe_cv(substantive_paras if len(substantive_paras) >= 2 else para_lengths), 2)
                multi_cite_sents = sum(
                    1 for s in all_sents if len(re.findall(r"\([^)]*(?:19|20)\d{2}[^)]*\)", s)) >= 2
                )
                jargon_matches = [m.group(0) for m in EN_STUDENT_JARGON_RE.finditer(full_plain)]
                opener_tics = [m.group(0).strip() for m in EN_STUDENT_OPENER_TICS_RE.finditer(nc_plain)]
                inline_tics = [m.group(0) for m in EN_STUDENT_INLINE_TICS_RE.finditer(nc_plain)]
                agreeing_while_hits = [m.group(0)[:80] for m in EN_AGREEING_WHILE_STATS_RE.finditer(nc_plain)]
                bridge_stubs = [
                    s for s in all_sents if len(s.split()) <= 8 and EN_STUDENT_BRIDGE_STUB_RE.search(s.strip())
                ]
                should_triads = [m.group(0)[:90] for m in EN_STUDENT_SHOULD_TRIAD_RE.finditer(full_plain)]
                quoted_words_n = sum(len((a or b).split()) for a, b in re.findall(r'"([^"\n]+)"|“([^”\n]+)”', full_plain))
                quote_pct = round(100.0 * quoted_words_n / max(total_words, 1), 1)

                # Anti-gaming naturalness checks (catches forced passive stats, artificial 'of' padding, location-tag spam & robotic 4-gram stamping)
                passive_stat_hits = [m.group(0) for m in EN_GAMING_PASSIVE_STAT_RE.finditer(uq_plain)]
                of_pad_matches = re.findall(
                    r"\b(?:the|their)\s+(?:two\s+|three\s+)?(?!(?:sale|back|front|end|start|rest|part|top|bottom|side|middle|lack|fear|use|role|cost|rate|risk|rise|fall|drop|loss|size|type|kind|form|way|fact|idea|view|case|time|date|day|year|age|name)\b)[a-z]{4,}\s+of\s+(?:the|their|those|these)\s+[a-z]{4,}\b",
                    uq_plain.lower(),
                )
                of_pad_pct = round(100.0 * len(of_pad_matches) / n_uq, 2)
                loc_tags = Counter(
                    m.group(0).lower()
                    for m in re.finditer(r"\bin\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?\b", uq_plain)
                    if m.group(0).lower() not in {"in addition", "in conclusion", "in fact", "in practice", "in general", "in short"}
                )
                loc_cap = max(6, math.ceil(n_uq / 85.0))
                spammed_locs = [f"{k} ({v}x)" for k, v in loc_tags.items() if v >= loc_cap]
                neg_pct = round(
                    100.0
                    * sum(1 for x in w_uq if x in {"not", "no", "never", "neither", "nor", "none", "without", "nothing", "nobody", "rarely", "seldom", "cannot"})
                    / n_uq,
                    2,
                )
                but_cnt = w_uq.count("but")
                w_hyph = re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*(?:'[A-Za-z]+)?", uq_plain)
                fourgrams = Counter(
                    tuple(t.lower() for t in g)
                    for g in zip(w_hyph, w_hyph[1:], w_hyph[2:], w_hyph[3:])
                    if sum(1 for tok in g if len(tok) >= 5 and "-" not in tok and not tok[0].isupper()) >= 2
                )
                repeat_cap = max(6, math.ceil(n_uq / 80.0))
                stamped_4grams = [" ".join(g) for g, cnt in fourgrams.items() if cnt >= repeat_cap]

                # Optional prompt / rubric / lecture-note verbatim 5-gram overlap check (--source)
                source_overlap_pct = 0.0
                source_echo_spans: list[str] = []
                if source_texts:
                    src_5grams: set[tuple[str, ...]] = set()
                    for stxt in source_texts:
                        sw = re.findall(r"[a-z]+", stxt.lower())
                        if len(sw) >= 5:
                            src_5grams.update(zip(sw, sw[1:], sw[2:], sw[3:], sw[4:]))
                    draft_w_simple = re.findall(r"[a-z]+", uq_plain.lower())
                    if len(draft_w_simple) >= 5 and src_5grams:
                        d5 = list(zip(
                            draft_w_simple,
                            draft_w_simple[1:],
                            draft_w_simple[2:],
                            draft_w_simple[3:],
                            draft_w_simple[4:],
                        ))
                        matched_idx = [i for i, g in enumerate(d5) if g in src_5grams]
                        source_overlap_pct = round(100.0 * len(matched_idx) / len(d5), 2)
                        # Group contiguous matched 5-gram indices into readable phrases
                        runs: list[tuple[int, int]] = []
                        for idx_m in matched_idx:
                            if runs and idx_m <= runs[-1][1] + 1:
                                runs[-1] = (runs[-1][0], idx_m)
                            else:
                                runs.append((idx_m, idx_m))
                        for r_start, r_end in runs:
                            span = " ".join(draft_w_simple[r_start : r_end + 5])
                            if span not in source_echo_spans:
                                source_echo_spans.append(span)

                be3_pass_raw = (
                    sum(1 for x in w_uq if x in {"be", "been", "being"})
                    + len(
                        re.findall(
                            r"\b(?:is|are|was|were|be|been|being)\s+(?:not\s+|also\s+|often\s+|mainly\s+|partly\s+|only\s+)?[a-z]+(?:ed|en|wn|lt)\b",
                            uq_plain.lower(),
                        )
                    )
                ) / n_uq * 100.0
                be3_pass_pct = round(be3_pass_raw, 2)
                with_p = round(100.0 * w_nc.count("with") / n_nc, 2)
                if_p = round(100.0 * w_nc.count("if") / n_nc, 2)
                w_le3_p = round(100.0 * sum(1 for x in w_uq if len(x) <= 3) / n_uq, 2)

                # Zero-penalty review advisory for single-paragraph / essay-wide noun hammering (e.g., 'office' 12x in 150w)
                proper_lc = {
                    tok.lower()
                    for bs in all_sents
                    for tok in re.findall(r"[A-Za-z]{4,}", bs)[1:]
                    if tok[0].isupper()
                }
                stem_fn = lambda tok: tok[:-1] if len(tok) >= 5 and tok.endswith("s") and not tok.endswith(("ss", "us", "is")) else tok
                repeated_para_nouns: list[str] = []
                for p_num, p_raw in body_prose:
                    pw = [
                        stem_fn(tok)
                        for tok in re.findall(r"[a-z]{4,}", p_raw.lower())
                        if tok not in EN_STUDENT_BIGRAM_STOP and tok not in proper_lc
                    ]
                    p_len = max(len(p_raw.split()), 1)
                    if p_len >= 70 and pw:
                        st_w, st_n = Counter(pw).most_common(1)[0]
                        st_pct = round(100.0 * st_n / p_len, 1)
                        if st_n >= 9 and st_pct >= 6.5:
                            repeated_para_nouns.append(f"P{p_num}:'{st_w}'({st_n}x/{p_len}w={st_pct}%)")
                doc_stems = [
                    stem_fn(tok)
                    for tok in w_nc
                    if len(tok) >= 4 and tok not in EN_STUDENT_BIGRAM_STOP and tok not in proper_lc
                ]
                if doc_stems:
                    dst_w, dst_n = Counter(doc_stems).most_common(1)[0]
                    dst_pct = round(100.0 * dst_n / max(n_nc, 1), 1)
                    if dst_n >= 20 and dst_pct >= 4.5:
                        repeated_para_nouns.append(f"doc:'{dst_w}'({dst_n}x/{n_nc}w={dst_pct}%)")

                student_cohesion.update({
                    "be3_pass_pct": be3_pass_pct,
                    "with_pct": with_p,
                    "if_pct": if_p,
                    "w_le3_pct": w_le3_p,
                    "quote_pct": quote_pct,
                    "cite_rate_100w": cite_rate_100w,
                    "max_para_authors": max_para_authors,
                    "multi_cite_sents": multi_cite_sents,
                    "jargon_hits": jargon_matches,
                    "opener_tics": opener_tics,
                    "inline_tics": inline_tics,
                    "agreeing_while_hits": agreeing_while_hits,
                    "bridge_stubs": bridge_stubs,
                    "should_triads": should_triads,
                    "passive_stat_hits": passive_stat_hits,
                    "of_pad_pct": of_pad_pct,
                    "stamped_4grams": stamped_4grams,
                    "repeated_para_nouns": repeated_para_nouns,
                    "source_overlap_pct": source_overlap_pct,
                    "source_echo_spans": source_echo_spans[:8],
                })
                if max_para_authors >= 3 or cite_rate_100w > 1.50:
                    student_cohesion_penalty += 4
                    student_cohesion_flags.append(
                        f"Literature roll-call density (max {max_para_authors} authors in one paragraph, {cite_rate_100w} cites/100w > 1.50): unpack 2-3 core sources deeply rather than skimming many abstracts"
                    )
                if multi_cite_sents >= 2:
                    student_cohesion_penalty += 2
                    student_cohesion_flags.append(
                        f"Multi-citation sentence stacking ({multi_cite_sents} sentences with >=2 separate year citations): unpack studies clearly instead of stacking bracketed citations across multiple sentences"
                    )
                if jargon_matches:
                    student_cohesion_penalty += min(9, len(jargon_matches) * 3)
                    student_cohesion_flags.append(
                        f"Journal-abstract / textbook / critic cliché ({jargon_matches[:5]}): replace econometric abstract labels, 'Historians debate...', or critic clichés with direct student wording"
                    )
                if opener_tics or inline_tics:
                    tic_samples = (opener_tics + inline_tics)[:5]
                    student_cohesion_penalty += min(9, len(opener_tics) * 2 + len(inline_tics) * 3)
                    student_cohesion_flags.append(
                        f"RLHF editorial / cover-letter tics ({tic_samples}): replace 'Even so / By contrast / Beyond X / This X matters / canned email closers' with plain student phrasing"
                    )
                if agreeing_while_hits:
                    student_cohesion_penalty += len(agreeing_while_hits) * 3
                    student_cohesion_flags.append(
                        f"False-contrast ', while' joining agreeing statistics ({agreeing_while_hits[:2]}): join agreeing survey figures with plain 'and'"
                    )
                if bridge_stubs:
                    student_cohesion_penalty += len(bridge_stubs) * 4
                    student_cohesion_flags.append(
                        f"Short abstract bridge stub ({bridge_stubs[:3]}): merge into a full explanatory clause instead of a <=8w announcement"
                    )
                if should_triads:
                    student_cohesion_penalty += 4
                    student_cohesion_flags.append(
                        f"Unsolicited 3-part 'should A, B, and C' prescription closer ({should_triads[0]}...): end directly with your earned judgment or specific recommendation"
                    )
                if be_uq_pct < 0.80:
                    student_cohesion_penalty += 4
                    student_cohesion_flags.append(
                        f"Over-compressed telegraphic active-verb prose (unquoted 'be' verbs = {be_uq_pct}% < 0.80%): allow natural 'is/are/was/were' predicates instead of hyper-compressed headlines"
                    )
                if quote_pct > 20.0:
                    student_cohesion_penalty += 4
                    student_cohesion_flags.append(
                        f"Quote-stitching mosaic ({quote_pct}% of words inside double quotes > 20.0%): quote only key phrases you analyze and explain context in your own words"
                    )
                if len(substantive_paras) >= 4 and para_cv_val < 0.18:
                    student_cohesion_penalty += 3
                    student_cohesion_flags.append(
                        f"Uniform paragraph bricks (para CV = {para_cv_val} < 0.18): let intro/conclusion and body paragraphs vary naturally in length"
                    )
                if passive_stat_hits:
                    student_cohesion_penalty += len(passive_stat_hits) * 4
                    student_cohesion_flags.append(
                        f"Anti-gaming naturalness veto — clunky passive stat reporting ({passive_stat_hits[:3]}): write natural active percentages ('71% of employees reported lower burnout')"
                    )
                if of_pad_pct >= 0.95:
                    student_cohesion_penalty += 7
                    student_cohesion_flags.append(
                        f"Anti-gaming naturalness veto — artificial 'the X of the/their Y' padding ({of_pad_pct}% >= 0.95%, e.g. {of_pad_matches[:3]}): use normal possessives ('the company's two claims')"
                    )
                if stamped_4grams:
                    student_cohesion_penalty += 3
                    student_cohesion_flags.append(
                        f"Anti-gaming naturalness veto — mechanical 4-word phrase stamping ({stamped_4grams[:3]}): vary surrounding clause structure naturally instead of stamping identical 4-word chunks"
                    )
                if spammed_locs:
                    student_cohesion_penalty += 7
                    student_cohesion_flags.append(
                        f"Anti-gaming naturalness veto — repetitive place-tag stamping ({spammed_locs}): name the city/place naturally and use pronouns or 'local' instead of repeating 'in [Place]' in every sentence"
                    )
                the_pct = round(100.0 * w_uq.count("the") / n_uq, 2)
                student_cohesion["the_pct"] = the_pct
                past_be_pct = round(100.0 * sum(1 for x in w_uq if x in {"was", "were"}) / n_uq, 2)
                awkward_able_hits = re.findall(
                    r"\b(?:is|are|was|were)\s+(?:not\s+)?able\s+to\s+(?:remember|forget|happen|occur)\b|\bable\s+to\s+[a-z]+\s+(?:much|far)\s+less\b",
                    uq_plain.lower(),
                )
                able_to_cnt = len(re.findall(r"\bable\s+to\b", uq_plain.lower()))
                if able_to_cnt >= max(3, math.ceil(n_uq / 180.0)) or awkward_able_hits:
                    student_cohesion_penalty += 6
                    student_cohesion_flags.append(
                        f"Anti-gaming naturalness veto — repetitive/awkward 'able to' ({awkward_able_hits or [f'{able_to_cnt}x']}): use plain 'can / cannot / could' or direct verbs instead of stuffing 'able to'"
                    )
                colleagues_cnt = len(re.findall(r"\band\s+colleagues\b", uq_plain.lower()))
                if colleagues_cnt >= 1:
                    student_cohesion_penalty += 3
                    student_cohesion_flags.append(
                        f"Journalistic citation phrasing ('and colleagues' x{colleagues_cnt}): use standard academic 'Author et al. (Year)' or '(Author et al., Year)' in coursework"
                    )
                subst_sents = [s.strip() for s in all_sents if len(s.split()) >= 6]
                if subst_sents:
                    last_s = subst_sents[-1]
                    hinge_n = len(re.findall(r"\b(?:rather\s+than|without\s+[a-z]+ing|whereas|while)\b", last_s, re.I))
                    if hinge_n >= 2 or re.search(
                        r",\s+and\s+[^.]{4,55}\s+are\s+(?:much\s+)?(?:fairer|better|practical|effective|sensible)\s+ways\s+to\b",
                        last_s,
                    ):
                        student_cohesion_penalty += 3
                        student_cohesion_flags.append(
                            f"Multi-hinge bow-tie or 'A, B, and C are better ways' closer ('{last_s[:75]}...'): end cleanly on one direct judgment without stacking multiple contrast hinges"
                        )
                s_mean_cur = round(safe_mean(slens), 1)
                ge30_cur = round(100.0 * sum(1 for sl in slens if sl >= 30) / max(len(slens), 1))
                if s_mean_cur > 29.5 and ge30_cur >= 48 and quote_pct < 2.0 and past_be_pct < 1.0:
                    student_cohesion_penalty += 7
                    student_cohesion_flags.append(
                        f"Bloated macro-summary sentence length (mean={s_mean_cur}w > 29.5w, >=30w={ge30_cur}%): split 32-45w summary sentences into readable 15-24w sentences"
                    )
                # Empirically validated failure-mode checks (0/32 false positives on HKDSE L5 humans)
                content_bgs = Counter(
                    f"{a} {b}"
                    for a, b in zip(w_nc, w_nc[1:])
                    if a not in EN_STUDENT_BIGRAM_STOP
                    and b not in EN_STUDENT_BIGRAM_STOP
                    and len(a) >= 3
                    and len(b) >= 3
                )
                top_bg, top_bg_n = content_bgs.most_common(1)[0] if content_bgs else ("", 0)
                top_bg_pct = round(100.0 * top_bg_n / max(n_nc, 1), 2)
                doc_nums = re.findall(r"\b\d+(?:[.,]\d+)?%?", nc_plain)
                num_rate_100w = round(100.0 * len(doc_nums) / max(n_nc, 1), 2)
                non_cite_years = len(re.findall(r"\b(?:1[789]|20)\d{2}\b", nc_plain))
                intro_sents = [s.strip() for s in all_sents if len(s.split()) >= 5][:3]
                mega_intro_hits = [
                    s[:85]
                    for s in intro_sents
                    if len(s.split()) >= 38
                    and len(re.findall(r"\b(?:although|while|unless|whereas|because|if)\b", s, re.I)) >= 2
                ]
                counterfactual_hits = [m.group(0)[:80] for m in EN_COUNTERFACTUAL_CLICHE_RE.finditer(nc_plain)]
                latinate_pct = round(
                    100.0 * sum(1 for w in w_nc if len(w) >= 7 and EN_LATINATE_NOUN_RE.search(w)) / max(n_nc, 1),
                    2,
                )
                hkdse_link_cnt = len(EN_HKDSE_LINK_RE.findall(nc_plain))
                rlhf_ord_hits = [m.group(0).strip() for m in EN_RLHF_ORDINAL_OPENER_RE.finditer(nc_plain)]
                p4_closer_hits = [m.group(0)[:80] for m in EN_P4_CLOSER_CLICHE_RE.finditer(nc_plain)]
                double_rel_42w_hits = [
                    s[:85]
                    for s in all_sents
                    if len(s.split()) >= 42 and EN_DOUBLE_REL_WHO_RE.search(s)
                ]
                tcb_cnt = len(re.findall(r"\bthis\s+can\s+(?:also\s+)?be\s+seen\s+in\b", nc_plain, re.I))
                its_cnt = len(re.findall(r"\bin\s+this\s+(?:same\s+)?study\b", nc_plain, re.I))
                nar_cite_cnt = len(
                    re.findall(
                        r"[A-Z][A-Za-zÀ-ÿ-]+(?:\s+(?:et\s+al\.|and\s+[A-Z][A-Za-zÀ-ÿ-]+|and\s+colleagues))?\s*\((?:19|20)\d{2}[a-z]?\)",
                        full_plain,
                    )
                )
                par_cite_cnt = len(re.findall(r"\([A-Z][^)]*(?:19|20)\d{2}[^)]*\)", full_plain))
                many_generic_open = bool(re.match(r"^\s*Many\s+[a-z]", full_plain))
                lab_abbr_cnt = len(
                    re.findall(
                        r"\b(?:dB(?:\(A\))?|ng/L|kWh|CO2|IL-6|ppm|mg/L|P\s*=\s*[\d.]+|p\s*=\s*[\d.]+)\b",
                        full_plain,
                    )
                )
                multi_dec_cnt = len(re.findall(r"\b\d+\.\d{2,}\b", nc_plain))
                student_cohesion.update({
                    "top_content_bigram": top_bg,
                    "top_bigram_count": top_bg_n,
                    "top_bigram_pct": top_bg_pct,
                    "num_rate_100w": num_rate_100w,
                    "non_cite_years": non_cite_years,
                    "mega_intro_hits": mega_intro_hits,
                    "counterfactual_hits": counterfactual_hits,
                    "latinate_pct": latinate_pct,
                    "hkdse_link_count": hkdse_link_cnt,
                    "lab_abbr_count": lab_abbr_cnt,
                    "multi_decimal_count": multi_dec_cnt,
                    "tcb_count": tcb_cnt,
                    "in_this_study_count": its_cnt,
                    "narrative_cites": nar_cite_cnt,
                    "parenthetical_cites": par_cite_cnt,
                    "many_generic_opener": many_generic_open,
                    "rlhf_ordinal_openers": rlhf_ord_hits,
                    "p4_closer_cliches": p4_closer_hits,
                    "double_relative_42w_hits": double_rel_42w_hits,
                })
                if tcb_cnt >= 2 or its_cnt >= 3:
                    student_cohesion_penalty += 6
                    student_cohesion_flags.append(
                        f"Cloned paragraph-entry template ('This can [also] be seen in' = {tcb_cnt}x, 'In this [same] study' = {its_cnt}x): use 'This can be seen in' at most ONCE (e.g. P2) and vary P3/P4 openings with direct narrative study citations or concrete context"
                    )
                if par_cite_cnt >= 4 and nar_cite_cnt == 0:
                    student_cohesion_penalty += 3
                    student_cohesion_flags.append(
                        f"All-parenthetical citation monotony ({par_cite_cnt} parenthetical vs 0 narrative cites): mix natural narrative citations ('Author (Year) tracked/surveyed...') with end-of-sentence '(Author, Year)' tags"
                    )
                if rlhf_ord_hits:
                    student_cohesion_penalty += 3
                    student_cohesion_flags.append(
                        f"Formulaic ordinal essay opener ({rlhf_ord_hits[:2]}): replace 'The first limit is / A second study confirms' with plain HKDSE linear signposts ('Firstly, ... / In addition, ... / Furthermore, ...') and concrete subject-first clauses"
                    )
                if p4_closer_hits:
                    student_cohesion_penalty += 3
                    student_cohesion_flags.append(
                        f"RLHF ironic / policy-prescription closer cliché ({p4_closer_hits[:2]}): replace 'at the exact point where / is not a sign that / pair X with Y so that' with plain, direct causal summary prose"
                    )
                if double_rel_42w_hits:
                    student_cohesion_penalty += 3
                    student_cohesion_flags.append(
                        f"Bloated 42w+ double-relative clause ('{double_rel_42w_hits[0]}...'): split 'who ..., and who ...' chains into two crisp 18-24w sentences"
                    )
                if top_bg_n >= 13 and top_bg_pct >= 2.80:
                    student_cohesion_penalty += 4
                    student_cohesion_flags.append(
                        f"Mechanical topic-bigram hammering ('{top_bg}' repeated {top_bg_n}x = {top_bg_pct}% >= 2.80%; all HKDSE L5 humans <= 2.20%): keep topic clear with natural pronouns or shorter head nouns instead of stamping the same 2-word phrase in nearly every sentence"
                    )
                if num_rate_100w >= 8.0 or (non_cite_years >= 12 and num_rate_100w >= 6.5):
                    student_cohesion_penalty += 4
                    student_cohesion_flags.append(
                        f"Number / Wikipedia-timeline dump ({num_rate_100w} numbers/100w, {non_cite_years} non-citation years): focus on 2-3 high-value empirical findings instead of cramming dozens of dates and statistics"
                    )
                if mega_intro_hits:
                    student_cohesion_penalty += 3
                    student_cohesion_flags.append(
                        f"Stacked multi-clause opening sentence ('{mega_intro_hits[0]}...'): split 38w+ multi-subordinator thesis sentences into two crisp, linear student sentences"
                    )
                if counterfactual_hits:
                    student_cohesion_penalty += 3
                    student_cohesion_flags.append(
                        f"Formulaic counterfactual history clause ({counterfactual_hits[:2]}): weigh concrete institutional or archival evidence directly instead of 'Without X, ... would not have...'"
                    )
                if re.search(r"\bto\s+(?:propose|suggest)\s+(?:two|three)\s+low-cost\s+(?:steps|ways|measures)\b", full_plain, re.I):
                    student_cohesion_penalty += 4
                    student_cohesion_flags.append(
                        "Synthetic proposal-opener cliché ('to propose two low-cost steps/ways'): state the specific subject or change directly ('writing regarding seat queues / to propose a clear-desk rule and evening study rooms')"
                    )
                if n_uq >= 350 and past_be_pct < 0.85 and quote_pct < 1.5 and but_cnt == 0 and neg_pct < 0.55:
                    student_cohesion_flags.append(
                        f"Flat affirmative encyclopedia tone (0 'but' contrasts, negation={neg_pct}% < 0.55%): argue directly against misconceptions or counter-claims using plain 'but', 'not', 'cannot', and 'does not mean'"
                    )
                long_echoes = [sp for sp in source_echo_spans if len(sp.split()) >= 18]
                if source_overlap_pct > 8.0:
                    student_cohesion_penalty += 8
                    student_cohesion_flags.append(
                        f"Severe prompt/note verbatim echoing ({source_overlap_pct}% 5-gram overlap > 8.0%; echoed: {(long_echoes or source_echo_spans)[:3]}): strip prompt/rubric/lecture notes to bare numbers/names and rewrite in fresh student clauses"
                    )
                elif source_overlap_pct > 5.5 or long_echoes:
                    student_cohesion_penalty += 7 if source_overlap_pct > 6.5 else 5
                    student_cohesion_flags.append(
                        f"Prompt/note verbatim echoing ({source_overlap_pct}% 5-gram overlap; echoed: {(long_echoes or source_echo_spans)[:3]}): strip prompt/rubric/lecture notes to bare numbers/names and rewrite in fresh student clauses"
                    )

    glossy_penalty = max(0, len(glossy_hits) - 2) * 2 if profile == "student" else len(glossy_hits) * 2
    ing_tail_penalty = 0 if profile == "student" else len(ing_tail_hits) * 2
    false_contrast_penalty = max(0, len(false_contrast_hits) - 1) * 3 if profile == "student" else len(false_contrast_hits) * 3
    ordinal_penalty = 0 if profile == "student" else len(ordinal_chain_hits) * 3
    thesis_penalty = 0 if profile == "student" else len(thesis_chain_hits) * 3

    score_issues = (
        false_contrast_penalty
        + len(cue_colon_hits) * 3
        + len(defensive_hits) * 2
        + glossy_penalty
        + signpost_penalty
        + weak_verb_penalty
        + en_narrative_penalty
        + ing_tail_penalty
        + student_cohesion_penalty
        + (max(0, len(plain_c2_hits) - c2_cap) if profile == "plain" else 0)
        + (4 if formal_contrast_warn and profile == "plain" else 0)
        + len(wall_sents) * 2
        + (len(mid_prose_bolds) * 2 if profile == "plain" else 0)
        + len(setext_traps) * 2
        + len(iso3_hits) * 3
        + len(syn_cycle_hits) * 2
        + len(wrapup_hits) * 2
        + ordinal_penalty
        + len(staccato_hits) * 3
        + len(stat_cannon_hits) * 2
        + max(0, len(fronted_ing_hits) - ing_cap) * 2
        + len(fronted_ing_chains) * 2
        + thesis_penalty
        + (max(0, len(non_cite_parens_all) - paren_cap) if profile == "plain" else 0)
    )
    pass_label = "PASS (Clean natural narrative prose)" if profile == "narrative" else "PASS (Clean natural academic prose)"
    verdict = (
        pass_label
        if score_issues <= 6
        else ("BORDERLINE (Fix flagged items)" if score_issues <= 16 else "FAIL (High density of synthetic patterns)")
    )

    return {
        "version": VERSION,
        "file": path,
        "lang": "en",
        "profile": profile,
        "total_words": total_words,
        "paragraphs": len(para_lengths),
        "para_mean_w": round(safe_mean(para_lengths), 1),
        "para_sd_w": round(safe_stdev(para_lengths), 1),
        "para_cv": round(safe_cv(para_lengths), 2),
        "dialogue_para_count": dialogue_para_count,
        "longest_narration_short_run": longest_narration_short_run,
        "sentences": len(slens),
        "sent_mean_w": round(safe_mean(slens), 1),
        "sent_sd_w": round(safe_stdev(slens), 1),
        "sent_cv": round(safe_cv(slens), 2),
        "mean_adj_jump_w": round(safe_mean(consec_deltas), 1),
        "spread": {
            "le12": short_n,
            "le12_pct": round(safe_pct(short_n, len(slens))),
            "13_25": med_n,
            "13_25_pct": round(safe_pct(med_n, len(slens))),
            "ge26": long_n,
            "ge26_pct": round(safe_pct(long_n, len(slens))),
            "ge30": over30_n,
            "ge30_pct": round(safe_pct(over30_n, len(slens))),
        },
        "opener_entropy_bits": opener_ent,
        "opener_entropy_norm": opener_ent_norm,
        "top_openers": top_openers,
        "mtld": mtld_val,
        "contrast_balance": {
            "while": n_while,
            "whereas": n_whereas,
            "yet": n_yet,
            "but": n_but,
            "over_formal": formal_contrast_warn,
        },
        "plain_c2_hits": plain_c2_hits,
        "formal_signpost_hits": formal_signpost_hits,
        "weak_verb_hits": weak_verb_hits,
        "unattributed_claim_hits": unattributed_claim_hits,
        "second_order_sheen_hits": second_order_sheen_hits,
        "wall_limit": wall_limit,
        "narrative_contrast_hits": narrative_contrast_hits,
        "micro_action_hits": micro_action_hits,
        "mental_restate_hits": mental_restate_hits,
        "wall_sents": wall_sents,
        "mid_prose_bolds": mid_prose_bolds,
        "setext_traps": setext_traps,
        "prose_semicolons": semi_outside,
        "em_dashes": em_dashes,
        "non_cite_parens": len(non_cite_parens_all),
        "false_contrast_hits": false_contrast_hits,
        "cue_colon_hits": cue_colon_hits,
        "defensive_hits": defensive_hits,
        "glossy_hits": glossy_hits,
        "ing_tail_hits": ing_tail_hits,
        "iso2_count": iso2_count,
        "iso3_hits": iso3_hits,
        "syn_cycle_hits": syn_cycle_hits,
        "wrapup_hits": wrapup_hits,
        "ordinal_chain_hits": ordinal_chain_hits,
        "staccato_hits": staccato_hits,
        "stat_cannon_hits": stat_cannon_hits,
        "fronted_ing_hits": fronted_ing_hits,
        "fronted_ing_chains": fronted_ing_chains,
        "thesis_chain_hits": thesis_chain_hits,
        "student_cohesion": student_cohesion,
        "student_cohesion_flags": student_cohesion_flags,
        "flags": flags,
        "score": score_issues,
        "verdict": verdict,
    }


def print_english_report(r: dict[str, Any]) -> None:
    sp = r["spread"]
    cb = r["contrast_balance"]
    print(f"=== STYLOMETRY, REGISTER & AI-PATTERN AUDIT (v{VERSION} · EN · profile={r['profile']}) ===")
    print(f"File: {r['file']} | Words: {r['total_words']}")
    print(f"Paragraphs (non-bullet): {r['paragraphs']} | mean={r['para_mean_w']}w, sd={r['para_sd_w']}w, CV={r['para_cv']}")
    print(
        f"Sentences: {r['sentences']} | mean={r['sent_mean_w']}w, sd={r['sent_sd_w']}w, "
        f"CV={r['sent_cv']} | mean adj jump={r['mean_adj_jump_w']}w"
    )
    print(
        f"Length spread: <=12w: {sp['le12']} ({sp['le12_pct']}%) | 13-25w: {sp['13_25']} ({sp['13_25_pct']}%) "
        f"| >=26w: {sp['ge26']} ({sp['ge26_pct']}%) | >=30w: {sp['ge30']} ({sp['ge30_pct']}%)"
    )
    print(
        f"Sentence-opener diversity: {round(r['opener_entropy_norm'] * 100, 1)}% "
        f"({r['opener_entropy_bits']} bits) | top openers: {r['top_openers']}"
    )
    print(f"Lexical diversity (MTLD): {r['mtld']}")
    contrast_note = (
        "  <-- OVER-FORMAL!"
        if (cb["over_formal"] and r["profile"] == "plain")
        else (" (high formal ratio — review-only in formal profile)" if cb["over_formal"] else " (balanced)")
    )
    print(
        f"[Register] Contrast balance: while={cb['while']}, whereas={cb['whereas']}, "
        f"yet={cb['yet']} vs plain but={cb['but']}{contrast_note}"
    )
    if r["profile"] == "plain":
        print(f"[Register] Obscure/C2 show-off words: {len(r['plain_c2_hits'])}")
        if r["plain_c2_hits"]:
            print(f"  -> {[f'P{i}:{w}' for i, _, w in r['plain_c2_hits'][:20]]}")
    else:
        print("[Register] Obscure/C2 vocabulary check: skipped (formal profile)")
    print(f"[Register] Wall sentences (>={r.get('wall_limit', 38)}w, non-bullet): {len(r['wall_sents'])}")
    for idx, h, sw, sn in r["wall_sents"]:
        print(f"  - [P{idx} | {h}] ({sw}w) {sn}...")
    print(
        f"[Formatting] Mid-prose bold spans: {len(r['mid_prose_bolds'])} "
        f"| Markdown setext '---' traps: {len(r['setext_traps'])}"
    )
    for idx, h, bm in r["mid_prose_bolds"]:
        print(f"  - [P{idx} | {h}] {bm}")
    for ln_no, prev_txt in r["setext_traps"]:
        print(f"  - [Line {ln_no}] Missing blank line before '---' after: {prev_txt}...")
    print(f"[Punctuation] Prose semicolons: {r['prose_semicolons']} | Em dashes (—): {r['em_dashes']}")
    print(f"[Structure] Non-citation parentheticals: {r['non_cite_parens']}")
    if r["profile"] == "narrative":
        print(
            f"[EN Narrative] Narrative contrasts: {len(r['narrative_contrast_hits'])} "
            f"| Micro-action stamps: {len(r['micro_action_hits'])} "
            f"| Mental restates: {len(r['mental_restate_hits'])} "
            f"| Dialogue paras: {r['dialogue_para_count']}"
        )
        for idx, h, kw in r["narrative_contrast_hits"][:8]:
            print(f"  - narrative-contrast [P{idx} | {h}] {kw}")
        for idx, h, kw in r["micro_action_hits"][:8]:
            print(f"  - micro-action [P{idx} | {h}] {kw}")
        for idx, h, kw in r["mental_restate_hits"][:8]:
            print(f"  - mental-restate [P{idx} | {h}] {kw}")
    print(
        f"[Priority 1] False contrasts: {len(r['false_contrast_hits'])} | Cue colons: {len(r['cue_colon_hits'])} "
        f"| Defensive hedging/bleed: {len(r['defensive_hits'])} | Glossy AI phrases: {len(r['glossy_hits'])} "
        f"| Formal signposts: {len(r['formal_signpost_hits'])} | Weak-verb shells: {len(r['weak_verb_hits'])} "
        f"| Trailing ', -ing': {len(r['ing_tail_hits'])}"
    )
    if r["weak_verb_hits"] and r["profile"] in ("plain", "narrative"):
        print(f"  -> weak-verb shells (clustered penalty): {[f'P{i}:{w}' for i, _, w in r['weak_verb_hits'][:12]]}")
    for idx, h, kw, sn in r["false_contrast_hits"][:10]:
        print(f"  - false-contrast [P{idx} | {h}] '{kw}' in: {sn}...")
    for idx, h, kw, sn in r["cue_colon_hits"][:10]:
        print(f"  - cue-colon [P{idx} | {h}] '{kw}' in: {sn}...")
    for idx, h, kw, sn in r["defensive_hits"][:12]:
        print(f"  - defensive [P{idx} | {h}] '{kw}' in: {sn}...")
    for idx, h, kw, sn in r["glossy_hits"][:10]:
        print(f"  - glossy [P{idx} | {h}] '{kw}' in: {sn}...")
    for idx, h, kw, sn in r["formal_signpost_hits"][:10]:
        print(f"  - signpost [P{idx} | {h}] '{kw}' in: {sn}...")
    for idx, h, kw, sn in r["ing_tail_hits"][:10]:
        print(f"  - ing-tail [P{idx} | {h}] '{kw}' in: {sn}...")

    print(
        f"[Structure] Iso 2-sent: {r['iso2_count']} | Iso 3-sent: {len(r['iso3_hits'])} "
        f"| Syn cycling: {len(r['syn_cycle_hits'])} | Wrap-ups: {len(r['wrapup_hits'])} "
        f"| Ordinals: {len(r['ordinal_chain_hits'])} | Staccato stubs: {len(r['staccato_hits'])}"
    )
    print(
        f"[Structure] Stat-cannon paras (>12 nums/100w): {len(r['stat_cannon_hits'])} "
        f"| Fronted '-ing' openers: {len(r['fronted_ing_hits'])} (chains: {len(r['fronted_ing_chains'])}) "
        f"| Uncited thesis chains: {len(r['thesis_chain_hits'])}"
    )
    for idx, h, sn in r["iso3_hits"][:6]:
        print(f"  - iso3 [P{idx} | {h}] {sn}...")
    for idx, h, sy in r["syn_cycle_hits"][:6]:
        print(f"  - syn-cycling [P{idx} | {h}] {sy}")
    for idx, h, sn in r["wrapup_hits"][:6]:
        print(f"  - wrap-up [P{idx} | {h}] {sn}...")
    for idx, h, sn in r["ordinal_chain_hits"][:6]:
        print(f"  - ordinal-chain [P{idx} | {h}] {sn}...")
    for idx, h, sn in r["staccato_hits"][:6]:
        print(f"  - staccato [P{idx} | {h}] {sn}")
    for idx, h, n_num, n_w, rate in r["stat_cannon_hits"][:6]:
        print(f"  - stat-cannon [P{idx} | {h}] {n_num} nums / {n_w}w ({rate}/100w)")
    for idx, h, sn in r["fronted_ing_chains"][:6]:
        print(f"  - fronted-ing-chain [P{idx} | {h}] {sn}...")

    show_formal_wv = r["profile"] == "formal" and len(r.get("weak_verb_hits", [])) >= 3
    show_en_narr_run = r["profile"] == "narrative" and r.get("longest_narration_short_run", 0) >= 3
    show_en_sheen = bool(r.get("second_order_sheen_hits"))
    if r.get("unattributed_claim_hits") or show_formal_wv or show_en_narr_run or show_en_sheen:
        print("[Review-Only Human Checks (0 score penalty)]")
        for idx, h, sn in r.get("unattributed_claim_hits", [])[:6]:
            print(f"  - unattributed claim [P{idx} | {h}] (verify source; never strip attribution into bare fact): {sn}...")
        for idx, h, kw in r.get("second_order_sheen_hits", [])[:6]:
            print(f"  - second-order polish sheen [P{idx} | {h}] (consider plainer, committed wording): '{kw}'")
        if show_formal_wv:
            print(f"  - formal weak-verb shells (0 penalty): {[f'P{i}:{w}' for i, _, w in r['weak_verb_hits'][:10]]}")
        if show_en_narr_run:
            print(f"  - consecutive short non-dialogue paragraphs (<=12w): {r['longest_narration_short_run']}")
    for idx, h, sn in r["thesis_chain_hits"][:6]:
        print(f"  - thesis-chain [P{idx} | {h}] {sn}...")

    if r["profile"] == "student" and r.get("student_cohesion"):
        sc = r["student_cohesion"]
        bg_str = (
            f" | top-bigram='{sc['top_content_bigram']}'({sc.get('top_bigram_count', 0)}x,{sc.get('top_bigram_pct', 0)}%)"
            if sc.get("top_content_bigram")
            else ""
        )
        num_str = f" | nums/100w={sc.get('num_rate_100w', 0)} | yrs={sc.get('non_cite_years', 0)}" if "num_rate_100w" in sc else ""
        print(
            f"[Student Cohesion Band] this={sc['this_pct']}% | as={sc['as_pct']}% | of+to={sc['of_to_pct']}% "
            f"| M50={sc.get('mattr50_nc', 0)} (<=0.840) | M100={sc['mattr100_nc']} (<=0.740) "
            f"| anchors={sc.get('anchored_body_paras', 'n/a')}{bg_str}{num_str}"
        )
        src_str = f" | source-5g-echo={sc.get('source_overlap_pct', 0.0)}% (<=5.0%)" if sc.get("source_overlap_pct") else ""
        print(
            f"[Journalistic & Anti-Gaming Check] when={sc['when_pct']}% (<=0.45%) | though={sc['though_pct']}% (<=0.25%) "
            f"| still={sc['still_pct']}% (<=0.35%) | colons={sc['prose_colons']} (<2) | of-pad={sc.get('of_pad_pct', 0)}% (<0.85%){src_str}"
        )
        unanch = sc.get("unanchored_body_paras") or []
        if unanch:
            print(
                f"  - [Review Advisory, 0 penalty] Unanchored body paragraph(s) {unanch} (zero dates/figures/named studies/quotes): "
                f"verify whether generic filler should be grounded in concrete evidence or tangible real-world specifics"
            )
        rep_nouns = sc.get("repeated_para_nouns") or []
        if rep_nouns:
            print(
                f"  - [Review Advisory, 0 penalty] High single-noun repetition {rep_nouns}: "
                f"read aloud and switch excess repeats naturally to pronouns ('they', 'it', 'these floors') once the referent is clear"
            )
        for sflag in r.get("student_cohesion_flags", []):
            print(f"  ! [Student Profile] {sflag}")

    if r["flags"]:
        print(f"\nAdditional paragraph warnings ({len(r['flags'])}):")
        for fl in r["flags"]:
            print("  !", fl)
    print(f"\nComposite Risk Score (v{VERSION}): {r['score']} -> {r['verdict']}")
    print("(Note: Structural & register audit; NOT a neural Turnitin/GPTZero predictor.)")


# ---------------------------------------------------------------------------
# Chinese Audit (Simplified & Traditional, General + Academic)
# ---------------------------------------------------------------------------


def split_sentences_zh(text: str) -> list[str]:
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return []
    parts = re.split(
        r"(?<=[。！？!?])(?=(?:[”’」』》）\)]|\[\^?\d+(?:[,\-–]\d+)*\])*(?:\s*[^。！？!?\s”’」』》）\)\[]|$))",
        cleaned,
    )
    sents: list[str] = []
    for p in parts:
        m = re.match(r"^((?:[”’」』》）\)]|\[\^?\d+(?:[,\-–]\d+)*\])+)(.*)$", p.strip())
        if m and sents:
            sents[-1] += m.group(1)
            rem = m.group(2).strip()
            if rem:
                sents.append(rem)
        else:
            st = p.strip()
            if st:
                sents.append(st)
    return sents


def zh_char_len(text: str) -> int:
    return len(re.sub(r"\s+", "", text))


def zh_opener_key(sent: str) -> str:
    compact = re.sub(r"\s+", "", sent)
    stripped = re.sub(r"^[^A-Za-z0-9\u4e00-\u9fff]+", "", compact)
    if not stripped:
        return ""
    m = re.match(r"^([\u4e00-\u9fff]{2,3}|[A-Za-z0-9]+)", stripped)
    return m.group(1)[:2] if m else stripped[:2]


def sent_skeleton_zh(sent: str) -> tuple[Any, ...]:
    n_chars = zh_char_len(sent)
    commas = sent.count("，") + sent.count("、")
    end_p = sent[-1] if sent else ""
    opener = sent[:2]
    if opener in ("首先", "其次", "再次", "最后", "最後", "此外", "然而", "因此", "总之", "總之"):
        op_cat = "DISCOURSE"
    elif opener in ("如果", "虽然", "雖然", "尽管", "儘管", "因为", "因為", "由于", "由於") or opener[:1] in ("当", "當"):
        op_cat = "SUBORD"
    elif opener[:1] in ("这", "這", "该", "該", "其"):
        op_cat = "DEMO"
    else:
        op_cat = "OTHER"
    return (op_cat, min(commas, 4), end_p, n_chars // 12)


def zh_para_lead(paragraph: str, width: int = 4) -> str:
    cleaned = ZH_PARA_LEAD_TRIM_RE.sub("", paragraph)
    cleaned = re.sub(r"\s+", "", cleaned)
    return cleaned[:width] if len(cleaned) >= 2 else ""


def is_dialogue_zh(text: str) -> bool:
    compact = re.sub(r"\s+", "", text)
    if not compact:
        return False
    if compact[0] in ("“", "「", "『"):
        return True
    quoted = re.findall(r"“[^”]*”|「[^」]*」|『[^』]*』", compact)
    if not quoted:
        return False
    quoted_len = sum(len(q) for q in quoted)
    return quoted_len / len(compact) >= 0.45


def longest_true_run(flags: list[bool]) -> int:
    best = 0
    cur = 0
    for f in flags:
        if f:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 0
    return best


def audit_chinese(
    path: str,
    paragraphs: list[tuple[str, str, bool, bool]],
    setext_traps: list[tuple[int, str]],
    profile: str,
) -> dict[str, Any]:
    all_sents: list[str] = []
    para_lengths: list[int] = []
    para_leads: list[str] = []
    short_12_flags: list[bool] = []
    short_20_flags: list[bool] = []
    narr_short_20_flags: list[bool] = []
    dialogue_para_count = 0
    total_chars = 0

    false_contrast_hits: list[tuple[int, str, str]] = []
    cue_colon_hits: list[tuple[int, str, str]] = []
    defensive_hits: list[tuple[int, str, str]] = []
    grand_hits: list[tuple[int, str, str]] = []
    elevation_hits: list[tuple[int, str, str]] = []
    causal_slide_hits: list[tuple[int, str, str]] = []
    academic_shell_hits: list[tuple[int, str, str]] = []
    lit_rollcall_hits: list[tuple[int, str, str]] = []
    subject_lock_hits: list[tuple[int, str, str]] = []
    ordinal_chain_hits: list[tuple[int, str, str]] = []
    low_entropy_paras: list[tuple[int, str, int, int]] = []
    buzzword_hits: list[tuple[int, str, str]] = []
    signpost_hits: list[tuple[int, str, str]] = []
    de_stack_hits: list[tuple[int, str, str]] = []
    dunhao_dense_hits: list[tuple[int, str, str]] = []
    halfwidth_hits: list[tuple[int, str, str]] = []
    wall_sents: list[tuple[int, str, int, str]] = []
    staccato_hits: list[tuple[int, str, str]] = []
    wrapup_hits: list[tuple[int, str, str]] = []
    gloss_explainer_hits: list[tuple[int, str, str]] = []
    strawman_opener_hits: list[tuple[int, str, str]] = []
    narrative_contrast_hits: list[tuple[int, str, str]] = []
    micro_action_hits: list[tuple[int, str, str]] = []
    mental_restate_hits: list[tuple[int, str, str]] = []
    weak_verb_hits: list[tuple[int, str, str]] = []
    syn_cycle_hits: list[tuple[int, str, str]] = []
    mid_prose_bolds: list[tuple[int, str, str]] = []
    stat_cannon_hits: list[tuple[int, str, int, int]] = []
    unattributed_claim_hits: list[tuple[int, str, str]] = []
    second_order_sheen_hits: list[tuple[int, str, str]] = []
    conj_count = 0
    narrative_cue_counts: dict[str, int] = {k: 0 for k in ZH_NARRATIVE_CUE_PATTERNS}
    iso2_count = 0
    iso3_hits: list[tuple[int, str, str]] = []

    curly_quotes = 0
    corner_quotes = 0
    em_dashes = 0
    semicolons = 0
    ordinal_run = 0
    prev_heading: str | None = None

    for idx, (heading, p, is_bullet, in_limitations) in enumerate(paragraphs, 1):
        if heading != prev_heading:
            ordinal_run = 0
            prev_heading = heading

        p_no_code = strip_inline_code_and_math(p)
        clean_p = re.sub(r"[*_]", "", p_no_code)
        plen = zh_char_len(clean_p)
        total_chars += plen
        if not is_bullet and plen > 0:
            para_lengths.append(plen)
            lead = zh_para_lead(clean_p)
            if lead:
                para_leads.append(lead)
            is_dial_p = is_dialogue_zh(clean_p)
            if is_dial_p:
                dialogue_para_count += 1
            short_12_flags.append(plen <= 12)
            short_20_flags.append(plen <= 20)
            narr_short_20_flags.append(plen <= 20 and not is_dial_p)
            if profile == "academic":
                for bm in re.findall(r"\*\*[^*]+\*\*", p_no_code):
                    mid_prose_bolds.append((idx, heading, bm))
                if plen >= 120:
                    p_no_years = re.sub(r"[（(][^）)\n]*(?:19|20)\d{2}[^）)\n]*[）)]", "", clean_p)
                    num_toks = re.findall(r"\d+(?:\.\d+)?(?:%|ms|GB|MB|KB|FPS|倍|个)?", p_no_years)
                    if len(num_toks) >= 12 and (len(num_toks) * 150.0 / plen) >= 10.0:
                        stat_cannon_hits.append((idx, heading, len(num_toks), plen))
            for grp in ZH_SYN_GROUPS:
                matched = [label for label, pat in grp if pat.search(clean_p)]
                if len(matched) >= 3:
                    syn_cycle_hits.append((idx, heading, "/".join(matched)))

        curly_quotes += len(re.findall(r"[“”]", clean_p))
        corner_quotes += len(re.findall(r"[「」『』]", clean_p))
        em_dashes += clean_p.count("——")
        semicolons += clean_p.count("；")

        sents = split_sentences_zh(clean_p)
        all_sents.extend(sents)
        skels = [sent_skeleton_zh(s) for s in sents]

        para_rollcalls = 0
        para_subject_lock = 0
        para_shell_or_buzz = 0

        short_run = 0
        for s_i, s in enumerate(sents):
            sl = zh_char_len(s)
            if sl >= 95 and not is_bullet:
                wall_sents.append((idx, heading, sl, s[:65]))
            is_dial_s = profile == "narrative" and is_dialogue_zh(s)
            if sl <= 12 and not is_bullet and not is_dial_s:
                short_run += 1
                if short_run >= 2:
                    staccato_hits.append((idx, heading, f"{sents[s_i - 1]} // {s}"))
            else:
                short_run = 0

            fc_spans: list[tuple[int, int]] = []
            for m in ZH_FALSE_CONTRAST_RE.finditer(s):
                false_contrast_hits.append((idx, heading, m.group(0)[:50]))
                fc_spans.append(m.span())

            if profile == "narrative":
                for m in ZH_NARRATIVE_CONTRAST_RE.finditer(s):
                    if any(not (m.end() <= a or m.start() >= b) for a, b in fc_spans):
                        continue
                    narrative_contrast_hits.append((idx, heading, m.group(0)[:50]))
                for m in ZH_MICRO_ACTION_RE.finditer(s):
                    micro_action_hits.append((idx, heading, m.group(0)))
                for m in ZH_MENTAL_RESTATE_RE.finditer(s):
                    mental_restate_hits.append((idx, heading, s[max(0, m.start() - 6) : m.end() + 18]))
                for cue_name, cue_pat in ZH_NARRATIVE_CUE_PATTERNS.items():
                    narrative_cue_counts[cue_name] += len(cue_pat.findall(s))

            for m in ZH_CUE_COLON_RE.finditer(s):
                cue_colon_hits.append((idx, heading, m.group(0)))

            for m in ZH_DEFENSIVE_ALWAYS_RE.finditer(s):
                # Avoid double-scoring identical clause already flagged by false contrast
                if any(a <= m.start() and m.end() <= b for a, b in fc_spans):
                    continue
                defensive_hits.append((idx, heading, m.group(0)))

            if not in_limitations:
                for m in ZH_LIMITATION_BLEED_RE.finditer(s):
                    defensive_hits.append((idx, heading, f"{m.group(0)} [非局限性章节]"))

            for m in ZH_GRAND_OPEN_CLOSE_RE.finditer(s):
                grand_hits.append((idx, heading, m.group(0)[:50]))
                para_shell_or_buzz += 1

            for m in ZH_ELEVATION_TAIL_RE.finditer(s):
                elevation_hits.append((idx, heading, m.group(0)))

            for m in ZH_BUZZWORD_RE.finditer(s):
                buzzword_hits.append((idx, heading, m.group(0)))
                para_shell_or_buzz += 1

            for m in ZH_SIGNPOST_RE.finditer(s):
                signpost_hits.append((idx, heading, m.group(0)))

            for m in ZH_WEAK_VERB_SHELL_RE.finditer(s):
                weak_verb_hits.append((idx, heading, m.group(0)))

            if not ZH_INLINE_CITE_RE.search(s):
                m_ua = ZH_UNATTRIBUTED_CLAIM_RE.search(s)
                if m_ua:
                    unattributed_claim_hits.append((idx, heading, s[:55]))
            for m_zso in ZH_SECOND_ORDER_SHEEN_RE.finditer(s):
                second_order_sheen_hits.append((idx, heading, m_zso.group(0)[:45]))

            conj_count += len(ZH_CONJUNCTION_RE.findall(s))

            for m in ZH_HALFWIDTH_PUNCT_RE.finditer(s):
                halfwidth_hits.append((idx, heading, m.group(0)))

            if profile == "academic":
                for m in ZH_GLOSS_EXPLAINER_RE.finditer(s):
                    gloss_explainer_hits.append((idx, heading, s[max(0, m.start() - 12) : m.end() + 18]))

            if s_i == 0 and not is_bullet and ZH_STRAWMAN_OPENER_RE.match(s):
                strawman_opener_hits.append((idx, heading, s[:55]))

            if profile == "academic":
                for m in ZH_CAUSAL_SLIDE_RE.finditer(s):
                    causal_slide_hits.append((idx, heading, m.group(0)[:60]))
                for m in ZH_ACADEMIC_SHELL_RE.finditer(s):
                    academic_shell_hits.append((idx, heading, m.group(0)[:50]))
                    para_shell_or_buzz += 1
                para_rollcalls += len(list(ZH_LIT_ROLLCALL_RE.finditer(s)))
                if ZH_SUBJECT_LOCK_RE.match(s):
                    para_subject_lock += 1

            if ZH_ORDINAL_OPENER_RE.match(s):
                ordinal_run += 1
                if ordinal_run == 3:
                    ordinal_chain_hits.append((idx, heading, s[:50]))
            elif sl > 12:
                ordinal_run = max(0, ordinal_run - 1) if ordinal_run < 3 else 0

            for clause in re.split(r"[，。！？；：\n]", s):
                c = clause.strip()
                if not c:
                    continue
                if len(c) <= 36 and c.count("的") >= 3:
                    de_stack_hits.append((idx, heading, c[:40]))
                if not is_bullet and c.count("、") >= 3:
                    dunhao_dense_hits.append((idx, heading, c[:45]))

        if sents and not any(ZH_ORDINAL_OPENER_RE.match(s) for s in sents):
            ordinal_run = 0

        if profile == "academic" and not is_bullet:
            if para_rollcalls >= 2:
                lit_rollcall_hits.append((idx, heading, f"{para_rollcalls}x 文献点名句 ({clean_p[:50]}...)"))
            if para_subject_lock >= 3:
                subject_lock_hits.append((idx, heading, f"{para_subject_lock}句以「本文/该模型」类固定主语开头"))
            has_concrete_anchor = bool(
                re.search(r"\d+(?:\.\d+)?%?|表\s*\d+|图\s*\d+|圖\s*\d+|公式\s*\d+|[（(](?:19|20)\d{2}[）)]|\[\^?\d+\]", clean_p)
            )
            if plen >= 110 and not has_concrete_anchor and para_shell_or_buzz >= 2:
                low_entropy_paras.append((idx, heading, plen, para_shell_or_buzz))

        if not is_bullet and len(sents) >= 3 and ZH_WRAPUP_CLOSER_RE.match(sents[-1]):
            wrapup_hits.append((idx, heading, sents[-1][:65]))

        if len(sents) >= 2:
            for k in range(len(skels) - 1):
                if skels[k] == skels[k + 1] and zh_char_len(sents[k]) >= 18:
                    iso2_count += 1
        if len(sents) >= 3:
            for k in range(len(skels) - 2):
                if skels[k] == skels[k + 1] == skels[k + 2] and zh_char_len(sents[k]) >= 18:
                    iso3_hits.append((idx, heading, " / ".join(x[:32] for x in sents[k : k + 3])))

    slens = [zh_char_len(s) for s in all_sents]
    short_n = sum(1 for x in slens if x <= 20)
    med_n = sum(1 for x in slens if 21 <= x <= 55)
    long_n = sum(1 for x in slens if x >= 56)
    consec_deltas = [abs(slens[i] - slens[i - 1]) for i in range(1, len(slens))]

    openers = [k for k in (zh_opener_key(s) for s in all_sents) if k]
    opener_ent = round(shannon_entropy(openers), 2)
    opener_ent_norm = normalized_entropy(openers)
    top_openers = Counter(openers).most_common(6)
    low_opener_ent_warn = profile == "academic" and len(openers) >= 10 and opener_ent_norm < 0.72

    k_chars = max(total_chars / 1000.0, 0.25)
    signpost_per_k = round(len(signpost_hits) / k_chars, 2)
    conj_per_k = round(conj_count / k_chars, 2)
    conj_dense_warn = total_chars > 400 and conj_per_k >= 18.0
    em_dash_per_k = round(em_dashes / k_chars, 2)
    mixed_quotes = curly_quotes > 0 and corner_quotes > 0

    # Strictly monotonic signpost penalty
    signpost_penalty = max(0, len(signpost_hits) - 2) + (2 if signpost_per_k > 3.5 and len(signpost_hits) >= 4 else 0)
    buzz_cap = max(2, round(total_chars / 1500))
    gloss_penalty = max(0, len(gloss_explainer_hits) - 1) * 2
    weak_verb_penalty = max(0, len(weak_verb_hits) - 1) * 2 if profile in ("general", "narrative") else 0
    mental_cap = max(1, round(total_chars / 1200))
    narrative_penalty = (
        len(narrative_contrast_hits) * 3
        + max(0, len(micro_action_hits) - 1) * 2
        + max(0, len(mental_restate_hits) - mental_cap) * 2
    ) if profile == "narrative" else 0

    para_median_c = round(statistics.median(para_lengths), 1) if para_lengths else 0.0
    short_para_le12_pct = round(safe_pct(sum(short_12_flags), len(para_lengths)), 1)
    short_para_le20_pct = round(safe_pct(sum(short_20_flags), len(para_lengths)), 1)
    longest_narration_short_run = longest_true_run(narr_short_20_flags)
    repeated_para_leads = [
        [lead, cnt] for lead, cnt in Counter(para_leads).most_common(6) if cnt >= 3
    ]
    compact_short_sents = [
        re.sub(r"\s+", "", s)
        for s in all_sents
        if 4 <= zh_char_len(s) <= 24
    ]
    repeated_short_sents = [
        [st, cnt] for st, cnt in Counter(compact_short_sents).most_common(6) if cnt >= 3
    ]

    med_pct = round(safe_pct(med_n, len(slens)))
    sent_cv_val = round(safe_cv(slens), 2)
    metronome_warn = len(slens) >= 15 and med_pct >= 78 and sent_cv_val < 0.45

    score_issues = (
        len(false_contrast_hits) * 3
        + len(cue_colon_hits) * 3
        + len(defensive_hits) * 2
        + len(grand_hits) * 3
        + len(elevation_hits) * 3
        + len(wrapup_hits) * 2
        + gloss_penalty
        + weak_verb_penalty
        + len(syn_cycle_hits) * 2
        + len(mid_prose_bolds) * 2
        + len(stat_cannon_hits) * 2
        + narrative_penalty
        + len(causal_slide_hits) * 3
        + len(academic_shell_hits) * 2
        + len(lit_rollcall_hits) * 3
        + len(subject_lock_hits) * 2
        + len(ordinal_chain_hits) * 3
        + len(low_entropy_paras) * 2
        + (3 if low_opener_ent_warn else 0)
        + max(0, len(buzzword_hits) - buzz_cap) * 2
        + signpost_penalty
        + len(de_stack_hits) * 2
        + len(dunhao_dense_hits) * 2
        + (3 if mixed_quotes else 0)
        + len(halfwidth_hits) * 2
        + (2 if em_dash_per_k > 2.5 and em_dashes >= 3 else 0)
        + len(wall_sents) * 2
        + len(staccato_hits) * 3
        + len(iso3_hits) * 3
        + len(setext_traps) * 2
    )
    verdict = (
        "PASS (中文表达自然)"
        if score_issues <= 6
        else ("BORDERLINE (建议修复标出项)" if score_issues <= 16 else "FAIL (AI 腔与结构模板特征较密集)")
    )

    return {
        "version": VERSION,
        "file": path,
        "lang": "zh",
        "profile": profile,
        "total_chars": total_chars,
        "paragraphs": len(para_lengths),
        "para_mean_c": round(safe_mean(para_lengths), 1),
        "para_median_c": para_median_c,
        "para_sd_c": round(safe_stdev(para_lengths), 1),
        "para_cv": round(safe_cv(para_lengths), 2),
        "short_para_le12_pct": short_para_le12_pct,
        "short_para_le20_pct": short_para_le20_pct,
        "longest_narration_short_run": longest_narration_short_run,
        "dialogue_para_count": dialogue_para_count,
        "repeated_para_leads": repeated_para_leads,
        "repeated_short_sents": repeated_short_sents,
        "sentences": len(slens),
        "sent_mean_c": round(safe_mean(slens), 1),
        "sent_sd_c": round(safe_stdev(slens), 1),
        "sent_cv": sent_cv_val,
        "mean_adj_jump_c": round(safe_mean(consec_deltas), 1),
        "opener_entropy_bits": opener_ent,
        "opener_entropy_norm": opener_ent_norm,
        "top_openers": top_openers,
        "low_opener_ent_warn": low_opener_ent_warn,
        "spread": {
            "le20": short_n,
            "le20_pct": round(safe_pct(short_n, len(slens))),
            "21_55": med_n,
            "21_55_pct": med_pct,
            "ge56": long_n,
            "ge56_pct": round(safe_pct(long_n, len(slens))),
        },
        "false_contrast_hits": false_contrast_hits,
        "cue_colon_hits": cue_colon_hits,
        "defensive_hits": defensive_hits,
        "grand_hits": grand_hits,
        "elevation_hits": elevation_hits,
        "wrapup_hits": wrapup_hits,
        "gloss_explainer_hits": gloss_explainer_hits,
        "strawman_opener_hits": strawman_opener_hits,
        "narrative_contrast_hits": narrative_contrast_hits,
        "micro_action_hits": micro_action_hits,
        "mental_restate_hits": mental_restate_hits,
        "weak_verb_hits": weak_verb_hits,
        "syn_cycle_hits": syn_cycle_hits,
        "mid_prose_bolds": mid_prose_bolds,
        "stat_cannon_hits": stat_cannon_hits,
        "unattributed_claim_hits": unattributed_claim_hits,
        "second_order_sheen_hits": second_order_sheen_hits,
        "conj_count": conj_count,
        "conj_per_k": conj_per_k,
        "conj_dense_warn": conj_dense_warn,
        "narrative_cue_counts": narrative_cue_counts if profile == "narrative" else {},
        "metronome_warn": metronome_warn,
        "causal_slide_hits": causal_slide_hits,
        "academic_shell_hits": academic_shell_hits,
        "lit_rollcall_hits": lit_rollcall_hits,
        "subject_lock_hits": subject_lock_hits,
        "ordinal_chain_hits": ordinal_chain_hits,
        "low_entropy_paras": low_entropy_paras,
        "buzzword_hits": buzzword_hits,
        "signpost_hits": signpost_hits,
        "signpost_per_k": signpost_per_k,
        "de_stack_hits": de_stack_hits,
        "dunhao_dense_hits": dunhao_dense_hits,
        "mixed_quotes": mixed_quotes,
        "curly_quotes": curly_quotes,
        "corner_quotes": corner_quotes,
        "halfwidth_hits": halfwidth_hits,
        "em_dashes": em_dashes,
        "em_dash_per_k": em_dash_per_k,
        "semicolons": semicolons,
        "wall_sents": wall_sents,
        "staccato_hits": staccato_hits,
        "iso2_count": iso2_count,
        "iso3_hits": iso3_hits,
        "setext_traps": setext_traps,
        "score": score_issues,
        "verdict": verdict,
    }


def print_chinese_report(r: dict[str, Any]) -> None:
    sp = r["spread"]
    print(f"=== STYLOMETRY & AI-PATTERN AUDIT (v{VERSION} · ZH 中文离线审计 · profile={r['profile']}) ===")
    print(f"File: {r['file']} | Non-space chars: {r['total_chars']}")
    print(f"Paragraphs (non-bullet): {r['paragraphs']} | mean={r['para_mean_c']}字, sd={r['para_sd_c']}字, CV={r['para_cv']}")
    print(
        f"Sentences: {r['sentences']} | mean={r['sent_mean_c']}字, sd={r['sent_sd_c']}字, "
        f"CV={r['sent_cv']} | mean adj jump={r['mean_adj_jump_c']}字"
    )
    print(
        f"Length spread: <=20字: {sp['le20']} ({sp['le20_pct']}%) | 21-55字: {sp['21_55']} ({sp['21_55_pct']}%) "
        f"| >=56字: {sp['ge56']} ({sp['ge56_pct']}%)"
    )
    print(
        f"Sentence-opener diversity (2-char): {round(r['opener_entropy_norm'] * 100, 1)}% "
        f"({r['opener_entropy_bits']} bits)"
        + ("  <-- LOW DIVERSITY!" if r["low_opener_ent_warn"] else "")
        + f" | top openers: {r['top_openers']}"
    )
    print(
        f"[Priority 1] 翻案腔假对比: {len(r['false_contrast_hits'])} | 提示语冒号: {len(r['cue_colon_hits'])} "
        f"| 防御性叠甲/渗漏: {len(r['defensive_hits'])} | 宏大开场/万能收尾: {len(r['grand_hits'])} "
        f"| 句尾升华小句: {len(r['elevation_hits'])} | 段尾小结句: {len(r['wrapup_hits'])}"
    )
    if r["profile"] == "academic":
        print(
            f"[ZH Academic] 三段式因果滑梯: {len(r['causal_slide_hits'])} | 学术万能套壳: {len(r['academic_shell_hits'])} "
            f"| 综述点名流水账: {len(r['lit_rollcall_hits'])} | 固定主语链: {len(r['subject_lock_hits'])} "
            f"| 低信息熵空话段: {len(r['low_entropy_paras'])}"
        )
    elif r["profile"] == "narrative":
        print(
            f"[ZH Narrative] 叙事否定转折: {len(r['narrative_contrast_hits'])} "
            f"| 摆拍微动作套词: {len(r['micro_action_hits'])} "
            f"| 心理直白复读: {len(r['mental_restate_hits'])} "
            f"| 对白段数: {r['dialogue_para_count']}"
        )
        for idx, h, kw in r["narrative_contrast_hits"][:8]:
            print(f"  - 叙事转折模板 [P{idx} | {h}] {kw}")
        for idx, h, kw in r["micro_action_hits"][:8]:
            print(f"  - 摆拍微动作 [P{idx} | {h}] {kw}")
        for idx, h, kw in r["mental_restate_hits"][:8]:
            print(f"  - 心理复读 [P{idx} | {h}] {kw}")
    for idx, h, kw in r["causal_slide_hits"][:8]:
        print(f"  - 因果滑梯 [P{idx} | {h}] {kw}")
    for idx, h, kw in r["academic_shell_hits"][:8]:
        print(f"  - 学术套壳 [P{idx} | {h}] {kw}")
    for idx, h, kw in r["lit_rollcall_hits"][:5]:
        print(f"  - 综述点名 [P{idx} | {h}] {kw}")
    for idx, h, kw in r["subject_lock_hits"][:5]:
        print(f"  - 主语固化 [P{idx} | {h}] {kw}")
    for idx, h, plen, cnt in r["low_entropy_paras"][:5]:
        print(f"  - 低信息熵空话段 [P{idx} | {h}] ({plen}字, 无数据/引文/图表锚点, 命中{cnt}处套话)")
    for idx, h, kw in r["false_contrast_hits"][:8]:
        print(f"  - 假对比 [P{idx} | {h}] {kw}")
    for idx, h, kw in r["cue_colon_hits"][:8]:
        print(f"  - 提示冒号 [P{idx} | {h}] {kw}")
    for idx, h, kw in r["defensive_hits"][:8]:
        print(f"  - 防御叠甲 [P{idx} | {h}] {kw}")
    for idx, h, kw in r["grand_hits"][:8]:
        print(f"  - 套话首尾 [P{idx} | {h}] {kw}")
    for idx, h, kw in r["elevation_hits"][:8]:
        print(f"  - 句尾升华 [P{idx} | {h}] {kw}")
    for idx, h, kw in r["wrapup_hits"][:8]:
        print(f"  - 段尾小结 [P{idx} | {h}] {kw}...")

    print(
        f"[Priority 2] AI热词/黑话: {len(r['buzzword_hits'])} "
        f"| 路标词: {len(r['signpost_hits'])} ({r['signpost_per_k']}/千字) "
        f"| 虚动词壳: {len(r['weak_verb_hits'])} "
        f"| 序数连环: {len(r['ordinal_chain_hits'])} | 层叠「的」: {len(r['de_stack_hits'])} "
        f"| 顿号过密: {len(r['dunhao_dense_hits'])} | 引文保姆直译: {len(r['gloss_explainer_hits'])}"
    )
    for idx, h, kw in r["gloss_explainer_hits"][:6]:
        print(f"  - 引文直译 [P{idx} | {h}] {kw}")
    if r["weak_verb_hits"] and r["profile"] in ("general", "narrative"):
        print(f"  -> 虚动词壳命中(成簇扣分): {[f'P{i}:{w}' for i, _, w in r['weak_verb_hits'][:12]]}")
    if r["buzzword_hits"]:
        print(f"  -> 热词命中: {[f'P{i}:{w}' for i, _, w in r['buzzword_hits'][:20]]}")
    if r["signpost_hits"]:
        print(f"  -> 路标命中: {[f'P{i}:{w}' for i, _, w in r['signpost_hits'][:15]]}")
    for idx, h, kw in r["ordinal_chain_hits"][:5]:
        print(f"  - 序数连环 [P{idx} | {h}] {kw}...")
    for idx, h, kw in r["de_stack_hits"][:6]:
        print(f"  - 层叠「的」 [P{idx} | {h}] {kw}")
    for idx, h, kw in r["dunhao_dense_hits"][:6]:
        print(f"  - 顿号过密 [P{idx} | {h}] {kw}")

    quote_status = "MIXED! (同时混用 “” 与 「」)" if r["mixed_quotes"] else "consistent"
    print(
        f"[Punctuation] 引号一致性: {quote_status} (弯引号={r['curly_quotes']}, 直角引号={r['corner_quotes']}) "
        f"| 中文夹半角标点: {len(r['halfwidth_hits'])}"
    )
    for idx, h, kw in r["halfwidth_hits"][:6]:
        print(f"  - 半角标点 [P{idx} | {h}] {kw}")
    print(
        f"[Punctuation] 破折号(——): {r['em_dashes']} ({r['em_dash_per_k']}/千字) "
        f"| 分号(；): {r['semicolons']} | Setext '---' 陷阱: {len(r['setext_traps'])}"
    )
    print(
        f"[Structure] 超长壁垒句(>=95字): {len(r['wall_sents'])} | 伪参差短句连发(<=12字): {len(r['staccato_hits'])} "
        f"| 同段同义轮换: {len(r['syn_cycle_hits'])} | 学术段中加粗: {len(r['mid_prose_bolds'])} "
        f"| 数据炮弹段: {len(r['stat_cannon_hits'])} | 相邻2句同构: {r['iso2_count']} | 相邻3句同构: {len(r['iso3_hits'])}"
    )
    for idx, h, sy in r["syn_cycle_hits"][:6]:
        print(f"  - 同义轮换 [P{idx} | {h}] {sy}")
    for idx, h, bm in r["mid_prose_bolds"][:6]:
        print(f"  - 段中加粗 [P{idx} | {h}] {bm}")
    for idx, h, n_num, plen in r["stat_cannon_hits"][:5]:
        print(f"  - 数据炮弹段 [P{idx} | {h}] ({n_num}个数值 / {plen}字，建议拆分至表格)")
    for idx, h, sl, sn in r["wall_sents"][:5]:
        print(f"  - 超长壁垒句 [P{idx} | {h}] ({sl}字) {sn}...")
    for idx, h, sn in r["staccato_hits"][:5]:
        print(f"  - 伪参差短句 [P{idx} | {h}] {sn}")
    for idx, h, sn in r["iso3_hits"][:5]:
        print(f"  - 三连同构 [P{idx} | {h}] {sn}...")
    for ln_no, prev_txt in r["setext_traps"]:
        print(f"  - [Line {ln_no}] '---' 前缺少空行: {prev_txt}...")

    dense_cues = [f"{k}×{v}" for k, v in r.get("narrative_cue_counts", {}).items() if v >= 3]
    show_narrative_review = r["profile"] == "narrative" and (
        r["longest_narration_short_run"] >= 3
        or r["short_para_le20_pct"] >= 30.0
        or r["repeated_para_leads"]
        or r["repeated_short_sents"]
        or dense_cues
    )
    show_general_rep = r["profile"] == "general" and (r["repeated_para_leads"] or r["repeated_short_sents"])

    show_acad_weak_verbs = r["profile"] == "academic" and len(r.get("weak_verb_hits", [])) >= 3
    show_conj_warn = bool(r.get("conj_dense_warn"))
    show_unattr = bool(r.get("unattributed_claim_hits"))
    show_zh_sheen = bool(r.get("second_order_sheen_hits"))

    if r["strawman_opener_hits"] or r["metronome_warn"] or show_narrative_review or show_general_rep or show_acad_weak_verbs or show_conj_warn or show_unattr or show_zh_sheen:
        print("[Review-Only 人工复核提示 (不计硬分)]")
        for idx, h, sn in r.get("unattributed_claim_hits", [])[:6]:
            print(f"  - 疑似无来源归属 [P{idx} | {h}] (请核实出处，切勿只删“研究表明”留裸事实): {sn}...")
        for idx, h, kw in r.get("second_order_sheen_hits", [])[:6]:
            print(f"  - 疑似二阶去味精装壳 [P{idx} | {h}] (可换更平实直白的真人措辞): '{kw}'")
        for idx, h, sn in r["strawman_opener_hits"][:5]:
            print(f"  - 疑似无名氏稻草人起手 [P{idx} | {h}] {sn}...")
        if show_acad_weak_verbs:
            print(
                f"  - 学术虚动词壳复查(不扣分): {[f'P{i}:{w}' for i, _, w in r['weak_verb_hits'][:10]]} "
                "（学术公文适量使用合法，仅在单句冗余时精简）"
            )
        if show_conj_warn:
            print(
                f"  - 显性连词密度偏高 ({r['conj_per_k']}/千字, 共 {r['conj_count']} 处)，"
                "建议默读检查能否用中文意合并置替代多余连词"
            )
        if r["metronome_warn"]:
            print(
                f"  - 句长分布偏均匀居中 (21-55字占 {sp['21_55_pct']}%, CV={r['sent_cv']})，"
                "建议默读确认是否呈平铺感（技术文档/方法段/商业报告句长偏均匀属正常，切勿刻意拆伪参差短句）"
            )
        if r["profile"] == "narrative":
            print(
                f"  - 段落节奏定位: 中位段长={r['para_median_c']}字 | <=12字段 {r['short_para_le12_pct']}% "
                f"| <=20字段 {r['short_para_le20_pct']}% | 最长连续非对白短段(<=20字)={r['longest_narration_short_run']}"
            )
        if r["repeated_para_leads"] and r["profile"] in ("narrative", "general"):
            leads_str = "，".join(f"{t}×{c}" for t, c in r["repeated_para_leads"])
            print(f"  - 重复段首(>=3次): {leads_str}")
        if r["repeated_short_sents"] and r["profile"] in ("narrative", "general"):
            sents_str = "，".join(f"{t}×{c}" for t, c in r["repeated_short_sents"])
            print(f"  - 重复短句(>=3次): {sents_str}")
        if dense_cues:
            print(f"  - 叙事常见衔接词复查(非禁用词): {'，'.join(dense_cues)}")

    print(f"\nComposite Risk Score (v{VERSION}): {r['score']} -> {r['verdict']}")
    print("(注：离线结构与语体审计，不代表商业 AI 检测器的神经网络预测分。)")


# ---------------------------------------------------------------------------
# Before/After Comparison Helper
# ---------------------------------------------------------------------------


def build_compare_summary(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    def _cnt(d: dict[str, Any], key: str) -> int:
        v = d.get(key, 0)
        if isinstance(v, bool):
            return int(v)
        if isinstance(v, list):
            return len(v)
        return int(v or 0)

    mismatch_warnings: list[str] = []
    if before.get("lang") and before.get("lang") != after.get("lang"):
        mismatch_warnings.append(f"Language mismatch: before={before.get('lang')} vs after={after.get('lang')}")
    if before.get("profile") and before.get("profile") != after.get("profile"):
        mismatch_warnings.append(f"Profile mismatch: before={before.get('profile')} vs after={after.get('profile')}")

    metrics = [
        ("Composite Risk Score", _cnt(before, "score"), _cnt(after, "score")),
        ("False Contrasts", _cnt(before, "false_contrast_hits"), _cnt(after, "false_contrast_hits")),
        ("Cue Colons", _cnt(before, "cue_colon_hits"), _cnt(after, "cue_colon_hits")),
        ("Defensive Writing", _cnt(before, "defensive_hits"), _cnt(after, "defensive_hits")),
        ("Ordinal Chains", _cnt(before, "ordinal_chain_hits"), _cnt(after, "ordinal_chain_hits")),
        ("Iso 3-sent Chains", _cnt(before, "iso3_hits"), _cnt(after, "iso3_hits")),
        ("Wall Sentences", _cnt(before, "wall_sents"), _cnt(after, "wall_sents")),
        ("Staccato Stubs", _cnt(before, "staccato_hits"), _cnt(after, "staccato_hits")),
        ("Setext '---' Traps", _cnt(before, "setext_traps"), _cnt(after, "setext_traps")),
    ]
    if after.get("lang") == "zh":
        metrics.extend([
            ("Causal Slides (因果滑梯)", _cnt(before, "causal_slide_hits"), _cnt(after, "causal_slide_hits")),
            ("Academic Shells (学术套壳)", _cnt(before, "academic_shell_hits"), _cnt(after, "academic_shell_hits")),
            ("Lit Roll-Call (综述点名)", _cnt(before, "lit_rollcall_hits"), _cnt(after, "lit_rollcall_hits")),
            ("Subject Lock (主语固化)", _cnt(before, "subject_lock_hits"), _cnt(after, "subject_lock_hits")),
            ("Low-Entropy Paras", _cnt(before, "low_entropy_paras"), _cnt(after, "low_entropy_paras")),
            ("Grand Open/Close", _cnt(before, "grand_hits"), _cnt(after, "grand_hits")),
            ("Elevation Tails (句尾升华)", _cnt(before, "elevation_hits"), _cnt(after, "elevation_hits")),
            ("Wrap-up Closers (段尾小结)", _cnt(before, "wrapup_hits"), _cnt(after, "wrapup_hits")),
            ("Quote Glosses (引文直译)", _cnt(before, "gloss_explainer_hits"), _cnt(after, "gloss_explainer_hits")),
            ("Narrative Contrasts (叙事)", _cnt(before, "narrative_contrast_hits"), _cnt(after, "narrative_contrast_hits")),
            ("Micro-Actions (微动作)", _cnt(before, "micro_action_hits"), _cnt(after, "micro_action_hits")),
            ("Mental Restate (心理复读)", _cnt(before, "mental_restate_hits"), _cnt(after, "mental_restate_hits")),
            ("Buzzwords (AI热词)", _cnt(before, "buzzword_hits"), _cnt(after, "buzzword_hits")),
            ("Weak-Verb Shells (虚动词)", _cnt(before, "weak_verb_hits"), _cnt(after, "weak_verb_hits")),
            ("Synonym Cycling (同义轮换)", _cnt(before, "syn_cycle_hits"), _cnt(after, "syn_cycle_hits")),
            ("Mid-prose Bolds (段中加粗)", _cnt(before, "mid_prose_bolds"), _cnt(after, "mid_prose_bolds")),
            ("Stat-Cannon Paras (数据炮)", _cnt(before, "stat_cannon_hits"), _cnt(after, "stat_cannon_hits")),
            ("Signposts (路标词)", _cnt(before, "signpost_hits"), _cnt(after, "signpost_hits")),
            ("Stacked '的'", _cnt(before, "de_stack_hits"), _cnt(after, "de_stack_hits")),
            ("Dense '、' Lists", _cnt(before, "dunhao_dense_hits"), _cnt(after, "dunhao_dense_hits")),
            ("Mixed Quotes", _cnt(before, "mixed_quotes"), _cnt(after, "mixed_quotes")),
            ("Half-width Punct", _cnt(before, "halfwidth_hits"), _cnt(after, "halfwidth_hits")),
        ])
    else:
        metrics.extend([
            ("Glossy AI Phrases", _cnt(before, "glossy_hits"), _cnt(after, "glossy_hits")),
            ("Formal Signposts", _cnt(before, "formal_signpost_hits"), _cnt(after, "formal_signpost_hits")),
            ("Weak-Verb Shells", _cnt(before, "weak_verb_hits"), _cnt(after, "weak_verb_hits")),
            ("Narrative Contrasts", _cnt(before, "narrative_contrast_hits"), _cnt(after, "narrative_contrast_hits")),
            ("Micro-Action Stamps", _cnt(before, "micro_action_hits"), _cnt(after, "micro_action_hits")),
            ("Mental Restatements", _cnt(before, "mental_restate_hits"), _cnt(after, "mental_restate_hits")),
            ("Trailing ', -ing'", _cnt(before, "ing_tail_hits"), _cnt(after, "ing_tail_hits")),
            ("Plain C2 Words", _cnt(before, "plain_c2_hits"), _cnt(after, "plain_c2_hits")),
            ("Mid-prose Bolds", _cnt(before, "mid_prose_bolds"), _cnt(after, "mid_prose_bolds")),
            ("Synonym Cycling", _cnt(before, "syn_cycle_hits"), _cnt(after, "syn_cycle_hits")),
            ("Wrap-up Closers", _cnt(before, "wrapup_hits"), _cnt(after, "wrapup_hits")),
            ("Fronted '-ing' Openers", _cnt(before, "fronted_ing_hits"), _cnt(after, "fronted_ing_hits")),
            ("Fronted '-ing' Chains", _cnt(before, "fronted_ing_chains"), _cnt(after, "fronted_ing_chains")),
            ("Stat-Cannon Paras", _cnt(before, "stat_cannon_hits"), _cnt(after, "stat_cannon_hits")),
            ("Thesis-Opener Chains", _cnt(before, "thesis_chain_hits"), _cnt(after, "thesis_chain_hits")),
            ("Non-Cite Parens", _cnt(before, "non_cite_parens"), _cnt(after, "non_cite_parens")),
        ])

    cv_before = float(before.get("sent_cv", 0.0) or 0.0)
    cv_after = float(after.get("sent_cv", 0.0) or 0.0)
    cv_delta = round(cv_after - cv_before, 2)

    ent_before = float(before.get("opener_entropy_norm", 0.0) or 0.0)
    ent_after = float(after.get("opener_entropy_norm", 0.0) or 0.0)
    artificial_burst_warn = cv_delta > 0.25 and _cnt(after, "staccato_hits") > _cnt(before, "staccato_hits")

    return {
        "before_file": before.get("file", ""),
        "after_file": after.get("file", ""),
        "before_verdict": before.get("verdict", ""),
        "after_verdict": after.get("verdict", ""),
        "mismatch_warnings": mismatch_warnings,
        "sent_cv": {"before": cv_before, "after": cv_after, "delta": cv_delta},
        "opener_diversity_pct": {
            "before": round(ent_before * 100, 1),
            "after": round(ent_after * 100, 1),
            "delta": round((ent_after - ent_before) * 100, 1),
        },
        "artificial_burst_warn": artificial_burst_warn,
        "deltas": [{"metric": name, "before": b, "after": a, "delta": a - b} for name, b, a in metrics],
    }


def print_compare_summary(cmp: dict[str, Any]) -> None:
    print("\n=== BEFORE vs AFTER COMPARISON ===")
    for warn in cmp["mismatch_warnings"]:
        print(f"  ! WARNING: {warn}")
    print(f"Verdict: {cmp['before_verdict']}  -->  {cmp['after_verdict']}")
    od = cmp["opener_diversity_pct"]
    print(
        f"Sentence CV: {cmp['sent_cv']['before']} -> {cmp['sent_cv']['after']} ({cmp['sent_cv']['delta']:+.2f}) | "
        f"Opener Diversity: {od['before']}% -> {od['after']}% ({od['delta']:+.1f}%)"
    )
    if cmp["artificial_burst_warn"]:
        print("  ! WARNING: Sentence CV jumped sharply alongside new staccato stubs — check for fake burstiness!")
    for row in cmp["deltas"]:
        if row["before"] != 0 or row["after"] != 0 or row["metric"] == "Composite Risk Score":
            label = pad_display(row["metric"], 28)
            print(f"  - {label}: {row['before']:>3} -> {row['after']:>3} ({row['delta']:+d})")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------


def collect_input_files(raw_inputs: list[str]) -> tuple[list[str], bool]:
    """Return (file_paths, is_batch). Preserves single-file semantics when given one non-directory path."""
    if len(raw_inputs) == 1 and not os.path.isdir(raw_inputs[0]):
        return [raw_inputs[0]], False

    found: list[Path] = []
    for raw in raw_inputs:
        p = Path(raw).expanduser()
        if p.is_file():
            found.append(p.resolve())
        elif p.is_dir():
            for item in p.rglob("*"):
                if (
                    item.is_file()
                    and item.suffix.lower() in BATCH_SUPPORTED_SUFFIXES
                    and not any(part in BATCH_SKIP_DIRS for part in item.parts)
                ):
                    found.append(item.resolve())
        else:
            found.append(p)
    unique = sorted(set(found), key=lambda x: str(x).casefold())
    return [str(x) for x in unique], True


def analyze_single_file(
    path: str,
    start_marker: str | None,
    end_marker: str | None,
    lang: str,
    profile: str,
    layout: str,
    source_texts: list[str] | None = None,
) -> dict[str, Any]:
    raw = read_text_auto(path)
    body, line_offset = strip_yaml_frontmatter(raw)
    setext_traps = find_setext_traps(body, line_offset)

    section = body
    if start_marker:
        pos = section.find(start_marker)
        if pos != -1:
            section = section[pos:]  # Preserve start heading so section-aware rules stay accurate
        else:
            print(f"Warning: --start marker '{start_marker}' not found; auditing from start of file.", file=sys.stderr)
    if end_marker:
        pos = section.find(end_marker)
        if pos != -1:
            section = section[:pos]
        else:
            print(f"Warning: --end marker '{end_marker}' not found; auditing through end of file.", file=sys.stderr)

    is_plain_txt = Path(path).suffix.lower() == ".txt"
    paragraphs = extract_paragraphs(section, layout=layout, is_plain_txt=is_plain_txt)
    joined_sample = "\n".join(p for _, p, _, _ in paragraphs)
    resolved_lang = detect_language(joined_sample) if lang == "auto" else lang
    resolved_profile = resolve_profile(resolved_lang, profile)

    if resolved_lang == "zh":
        return audit_chinese(path, paragraphs, setext_traps, resolved_profile)
    return audit_english(path, paragraphs, setext_traps, resolved_profile, source_texts=source_texts)


def audit_markdown(
    paths: list[str],
    start_marker: str | None,
    end_marker: str | None,
    lang: str,
    profile: str,
    layout: str,
    as_json: bool,
    out_path: str | None,
    compare_path: str | None,
    fail_on: str,
    source_paths: list[str] | None = None,
) -> int:
    files, is_batch = collect_input_files(paths)
    if not files:
        print("Error: No readable .md or .txt files found in input paths.", file=sys.stderr)
        return 2

    loaded_sources: list[str] = []
    for sp in source_paths or []:
        try:
            loaded_sources.append(read_text_auto(sp))
        except ValueError as exc:
            print(f"Error: Cannot read --source file '{sp}': {exc}", file=sys.stderr)
            return 2

    if is_batch:
        if out_path or compare_path:
            print("Error: --out and --compare only support single-file mode.", file=sys.stderr)
            return 2

        results: list[dict[str, Any]] = []
        errors: list[dict[str, str]] = []
        for fpath in files:
            try:
                results.append(
                    analyze_single_file(
                        fpath, start_marker, end_marker, lang, profile, layout, source_texts=loaded_sources
                    )
                )
            except ValueError as exc:
                errors.append({"file": fpath, "error": str(exc)})

        if as_json:
            print(json.dumps({"version": VERSION, "batch": True, "files": results, "errors": errors}, ensure_ascii=False, indent=2))
        else:
            print(f"=== BATCH STYLOMETRY AUDIT (v{VERSION} · {len(results)} files) ===")
            pass_n = sum(1 for r in results if r["score"] <= 6)
            border_n = sum(1 for r in results if 6 < r["score"] <= 16)
            fail_n = sum(1 for r in results if r["score"] > 16)
            for r in results:
                size_str = f"{r['total_chars']}字" if r["lang"] == "zh" else f"{r['total_words']}w"
                print(
                    f"  - [{r['lang']}/{r['profile']}] score={r['score']:>3} | {size_str:>7} | "
                    f"paras={r['paragraphs']:>3} | {r['verdict']} | {r['file']}"
                )
            print(f"Summary: PASS={pass_n} | BORDERLINE={border_n} | FAIL={fail_n} | ERRORS={len(errors)}")
            for err in errors:
                print(f"  ! Error [{err['file']}]: {err['error']}", file=sys.stderr)

        if not results and errors:
            return 2
        if fail_on == "fail" and any(r["score"] > 16 for r in results):
            return 1
        if fail_on == "borderline" and any(r["score"] > 6 for r in results):
            return 1
        return 0

    path = files[0]
    try:
        result = analyze_single_file(
            path, start_marker, end_marker, lang, profile, layout, source_texts=loaded_sources
        )
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    cmp_summary: dict[str, Any] | None = None
    if compare_path:
        try:
            before_data = json.loads(read_text_auto(compare_path))
        except (ValueError, json.JSONDecodeError) as exc:
            print(f"Error: Cannot load --compare JSON '{compare_path}': {exc}", file=sys.stderr)
            return 2
        cmp_summary = build_compare_summary(before_data, result)
        result["comparison"] = cmp_summary

    if out_path:
        try:
            with open(out_path, "w", encoding="utf-8", newline="\n") as out_f:
                json.dump(result, out_f, ensure_ascii=False, indent=2)
                out_f.write("\n")
        except OSError as exc:
            print(f"Error: Cannot write --out file '{out_path}': {exc}", file=sys.stderr)
            return 2

    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        if result["lang"] == "zh":
            print_chinese_report(result)
        else:
            print_english_report(result)
        if cmp_summary:
            print_compare_summary(cmp_summary)

    if fail_on == "fail" and result["score"] > 16:
        return 1
    if fail_on == "borderline" and result["score"] > 6:
        return 1
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(
        description=f"Offline bilingual (EN/ZH) stylometry, anti-defensive & AI-pattern auditor (v{VERSION})."
    )
    ap.add_argument("paths", nargs="+", help="Path(s) to Markdown/TXT file(s) or directory for batch audit.")
    ap.add_argument("--lang", choices=["auto", "en", "zh"], default="auto", help="Language mode (default: auto).")
    ap.add_argument(
        "--profile",
        choices=["auto", "plain", "formal", "student", "general", "academic", "narrative"],
        default="auto",
        help="Register profile: EN uses 'plain' (default ESL-friendly), 'formal', 'student' (coursework/essays), or 'narrative'; ZH uses 'academic' (default), 'general', or 'narrative'.",
    )
    ap.add_argument(
        "--layout",
        choices=["auto", "markdown", "lines"],
        default="auto",
        help="Paragraph layout mode: 'auto' (detects single-newline TXT vs Markdown), 'markdown', or 'lines'.",
    )
    ap.add_argument(
        "--source",
        action="append",
        default=[],
        help="Optional prompt, rubric, or lecture-note file(s) to check for verbatim 5-gram echoing (repeatable).",
    )
    ap.add_argument("--start", default=None, help="Optional start marker heading (e.g. '## Abstract').")
    ap.add_argument("--end", default=None, help="Optional end marker heading (e.g. '## References').")
    ap.add_argument("--out", default=None, help="Write structured UTF-8 JSON snapshot to this file (safe on Windows PowerShell).")
    ap.add_argument("--json", action="store_true", help="Print structured JSON report to stdout.")
    ap.add_argument("--compare", default=None, help="Path to a previous JSON baseline for before/after diff.")
    ap.add_argument(
        "--fail-on",
        choices=["none", "fail", "borderline"],
        default="none",
        help="Return exit code 1 if verdict reaches threshold (useful for CI; default: none).",
    )
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    args = ap.parse_args()
    sys.exit(
        audit_markdown(
            args.paths,
            args.start,
            args.end,
            args.lang,
            args.profile,
            args.layout,
            args.json,
            args.out,
            args.compare,
            args.fail_on,
            args.source,
        )
    )
