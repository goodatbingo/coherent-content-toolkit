# Cross-Document Coherence Audit
## Distributed Coherence Toolkit × Content Systems Playbook

**Audit date:** March 22, 2026
**Auditor:** Claude (using Campbell's cohesion → continuity → coherence framework)
**Scope:** All files in both document sets, assessed for alignment across the three dimensions

---

## Executive Summary

These two document sets share a common intellectual ancestor and a compatible worldview, but they were clearly written for different audiences at different altitudes. The Distributed Coherence Toolkit (DCT) is a **universal framework** — channel-agnostic, industry-agnostic, built on Campbell's theoretical foundations. The Content Systems Playbook (CSP) is a **domain-specific implementation** — scoped to regulated financial services, post-login experiences, and AI-enabled content operations.

The good news: there's no conceptual conflict between them. The bad news: neither document set acknowledges or references the other, which means a reader encountering both will have to construct the relationship themselves. That's an unnecessary cognitive tax — and, ironically, a textbook continuity break.

**Overall assessment:**

| Dimension | Rating | Summary |
|-----------|--------|---------|
| **Cohesion** | Moderate | Shared concepts but different terminology, structure, and formatting conventions |
| **Continuity** | Weak | No cross-references, no shared navigation, no explicit parent-child relationship |
| **Coherence** | Strong potential, unrealized | A reader who knows both sets will see unity; a reader who doesn't will see two unrelated projects |

---

## Part 1: Cohesion Audit

Cohesion is what you design — the formal links (terminology, structure, visual cues, tone) that signal relationships between content elements. Here's where these two document sets stand.

### 1.1 Terminology Alignment

This is the most actionable finding. The two sets use **different terms for overlapping concepts**, which is a classic similarity-violation in Gestalt terms — things that serve the same purpose don't look alike.

| Concept | DCT Term | CSP Term | Conflict Level |
|---------|----------|----------|----------------|
| Non-negotiable content rules | "Coherence markers" | "Level 1 principles (Accuracy, Accessibility)" | **High** — same idea, completely different vocabulary |
| How to handle content trade-offs | "Decision Framework Cards" (7 cards) | "Decision Frameworks for Regulated Flows" (conciseness vs. completeness) | **Medium** — same shape, different scope |
| Content structure templates | "Adaptive Content Patterns" (6 patterns) | "Pattern Anatomy with Compliance Hooks" (error messages only) | **Medium** — CSP is a deep-dive on one DCT pattern |
| Content classification system | "Content Source Types" (Core, Reference, Operational, Conversational) | Not present | **Low** — CSP doesn't address this, no conflict |
| Measurement approach | "Coherence Metrics Canvas" (4 quadrants) | "Metrics" (4 families: Efficiency, Quality, Risk, Impact) | **High** — different frameworks measuring different things with no bridge |
| How to document variations | "Variation Rationale Log" | Not present | **Low** — no conflict |
| Quick-reference guidance | "Content Principle Cards" (7 cards) | "Principle Hierarchy" (3 levels) | **High** — both claim to be the arbitration system for content decisions |
| AI implementation guidance | Not present as a standalone resource | "AI-Ready Rules" (comprehensive YAML schemas) | **Low** — CSP extends where DCT doesn't go |
| Tone calibration | Card 3: "Match Tone to Stakes" + Card 5: "Urgent vs. Patient Tone" | Tone modifiers in YAML: `severity_critical: { urgency: 0.9, warmth: 0.2 }` | **Medium** — same concept, one is human-readable, the other is machine-readable |

**Finding:** Three high-conflict terminology gaps mean a reader moving between these documents will encounter what Campbell calls **cue conflict** — similar concepts dressed in different formal clothes, making it harder to construct grouping.

### 1.2 Structural Parallelism

The two sets use **fundamentally different document architectures**.

**DCT structure:** Each file is a standalone workshop or reference card. Files follow a consistent internal pattern: "What This Is" → explanation → worksheet/framework → examples → usage notes. The tone is consultative and facilitative ("work through this with your team").

**CSP structure:** Files are chapters in a sequential playbook. They vary widely in depth — from 8 lines (context.md) to 300+ lines (ai-ready-rules.md, pattern-anatomy.md). Heavy use of YAML schemas and code blocks. The tone is prescriptive and implementation-ready ("here are the rules").

| Structural Element | DCT | CSP | Parallel? |
|-------------------|-----|-----|-----------|
| File naming convention | Numbered (00-08) | Descriptive slugs | No |
| Section headers | Consistent "What This Is" opener | Varies ("So what's this about?", "AI Role Definition", etc.) | No |
| Examples format | Prose variations showing same content in different contexts | Structured What/Why/Impact/Recovery anatomy | No |
| Machine-readable schemas | Not present | YAML throughout | No |
| Navigation | None (standalone files) | Relative links (← Back / Next →) | No |
| Attribution | "Part of the Distributed Coherence Toolkit by Scott Pierce / Good at Bingo" | None | No |

**Finding:** The structural dissimilarity is appropriate given different audiences and purposes — but it means the documents don't *look* like siblings. Without explicit connection, a reader applies the Gestalt principle of similarity in reverse: these look different, so they must be unrelated.

### 1.3 Tone and Voice

Both document sets are well-written, confident, and practitioner-oriented. But there's a noticeable register shift:

**DCT voice:** Warm, educational, uses analogies freely (jazz quartets, constellations, music). Speaks to the reader as a peer exploring ideas together. Uses "we" and "your team." Explains *why* before *what*.

**CSP voice:** Efficient, direct, assumes context. Speaks to the reader as a colleague who already gets the philosophy and needs the implementation specs. Uses imperative mood. Leads with *what* and *how*, with *why* compressed into brief asides.

This is actually a **reinforcement** signal, not a conflict — the tone shift matches the purpose shift (theory → implementation). But without framing, a reader could experience it as two different authors who happen to cover adjacent territory.

### 1.4 Cohesion Score

| Cohesion Dimension | Score (1-5) | Notes |
|-------------------|-------------|-------|
| Terminology alignment | 2 | Multiple overlapping concepts with different names |
| Structural parallelism | 2 | Different architectures, naming conventions, file structures |
| Visual/formatting consistency | 2 | DCT uses tables + prose; CSP uses YAML + code blocks |
| Tone trajectory | 3 | Appropriate shift, but unframed |
| Cross-referencing | 1 | Zero explicit links between document sets |
| **Overall Cohesion** | **2.0** | Formal links between the sets are weak to absent |

---

## Part 2: Continuity Audit

Continuity is the felt flow — the perceptual experience of moving through content that feels like one evolving thing rather than disconnected pieces. This is where these two document sets struggle most.

### 2.1 Reader Journey Mapping

There is no designed path between these documents. A reader might arrive at either set first, and there's no bridge in either direction.

**Scenario A: Reader starts with DCT, then discovers CSP.**

They'd recognize familiar ideas — error message patterns, decision frameworks, principle hierarchies — but wrapped in unfamiliar terms and formats. The experience would be: "Oh, this is doing something similar... I think? But it doesn't reference anything I just read." Like walking into a cover band that's playing the same songs in a different key without announcing the set list.

**Scenario B: Reader starts with CSP, then discovers DCT.**

They'd likely experience the DCT as "the theory behind what I've been implementing" — which is accurate — but they'd have to make that connection themselves. The CSP never says "this is built on distributed coherence principles" or "for the theoretical foundations, see the Toolkit."

**Scenario C: Reader has both and needs to use them together.**

This is the most likely real scenario, and it's where the continuity gap is most costly. There's no map showing: "When you need X, go to DCT resource Y. When you need the finserv implementation, go to CSP file Z."

### 2.2 Transition Analysis

Using Campbell's continuation principle — does the reader's path feel like following a trail or teleporting between rooms?

| Transition | Experience | Continuity Rating |
|-----------|-----------|-------------------|
| DCT Error Pattern (02) → CSP Pattern Anatomy | Teleportation. Same topic (error messages), but DCT gives a high-level pattern with required/contextual elements, while CSP gives a deep structural anatomy with YAML. No handoff. | 1/5 |
| DCT Decision Cards (03) → CSP Decision Frameworks | Disorienting. DCT has 7 cards covering 7 different trade-offs. CSP has 1 framework covering conciseness vs. completeness. Feels like a zoom-in, but nothing frames it as such. | 2/5 |
| DCT Coherence Markers (01) → CSP Principle Hierarchy | **Conflict.** Both claim to be the arbitration system. DCT says coherence markers (User Agency, Complexity, Trust, Balance, Attention) are your non-negotiables. CSP says Accuracy > Accessibility > Clarity > Efficiency > Warmth. These aren't contradictory, but they operate at different levels — DCT's markers are about *relationship with users*, CSP's principles are about *content quality*. Without framing, a team would be confused about which system to follow. | 1/5 |
| DCT Metrics Canvas (05) → CSP Metrics | Parallel but disconnected. DCT measures coherence across 4 quadrants (Brand, Functional, Value, Operational). CSP measures content operations across 4 families (Efficiency, Quality, Risk, Impact). These are complementary — DCT measures whether content *feels unified*, CSP measures whether the *system works*. But neither points to the other. | 2/5 |
| DCT Content Source Types (04) → CSP (no equivalent) | Dead end. The DCT's source type classification (Core, Reference, Operational, Conversational) maps beautifully to the CSP's domain — legal disclaimers are Reference content, error messages are Operational, chatbot responses are Conversational. But the CSP doesn't use these categories. | 1/5 |
| DCT Principle Cards (07) → CSP AI-Ready Rules | **Strongest bridge.** Cards like "Respect User Attention," "Match Tone to Stakes," and "Be Honest About Limitations" are the human-readable versions of what the CSP encodes in YAML. A reader could move between them and feel the connection — this is the one area where continuity almost works naturally. | 3/5 |

### 2.3 Continuity Score

| Continuity Dimension | Score (1-5) | Notes |
|---------------------|-------------|-------|
| Cross-document navigation | 1 | No links, no "see also," no shared index |
| Conceptual handoffs | 2 | Overlapping ideas exist but aren't bridged |
| Progressive disclosure | 1 | No designed path from theory (DCT) to implementation (CSP) |
| Transition smoothness | 2 | Register and format shifts are jarring without framing |
| **Overall Continuity** | **1.5** | Moving between these sets feels like switching books |

---

## Part 3: Coherence Audit

Coherence is reader-constructed — the sense that these documents form a unified, meaningful whole. This is where Campbell's most important insight applies: you can't guarantee coherence by controlling content alone. It depends on what the reader brings.

### 3.1 Reader-Constructed Meaning Analysis

**For a reader who knows Campbell's framework:** High coherence. They'll see the DCT as the theoretical and universal layer, and the CSP as a domain-specific instantiation. The relationship is obvious *if you already have the mental model to construct it.*

**For a reader who doesn't know Campbell:** Low coherence. They'll see two document sets that cover adjacent territory with different vocabularies, and they'll wonder whether they should follow one, the other, or both. This is Campbell's "low cohesion, high coherence for experts" failure mode — it works if you already get it, but it's impenetrable if you don't.

### 3.2 Conceptual Alignment (The Good News)

Despite the surface-level gaps, these documents are **deeply compatible** at the conceptual level. They're not just non-contradictory — they're complementary in a way that could be extremely powerful if made explicit.

| DCT Concept | CSP Implementation | Relationship |
|------------|-------------------|-------------|
| "You design cohesion; readers construct coherence" | Pattern Anatomy gives designers composable elements rather than copy-paste templates | CSP *applies* the insight without citing it |
| Coherence markers as non-negotiables | Level 1 principles (Accuracy, Accessibility) as non-negotiables | Same governance philosophy, different content |
| Adaptive patterns with Required + Contextual elements | Error anatomy with Required + Conditional elements | Identical structural approach |
| Decision Framework Cards for trade-offs | Conciseness vs. Completeness framework for trade-offs | CSP is one card from the DCT deck, deeply elaborated |
| Content Source Types with governance models | Operating Model with RACI and workflows | CSP's operating model could be mapped to source types |
| "Principled variation, not enforced uniformity" | AI rules that allow wording decisions within guidelines | Same philosophy, implemented in YAML |
| Gestalt proximity/similarity/continuation | Channel adaptations (Mobile compressed, Voice sequential, API structured) | CSP applies Gestalt without naming it |

### 3.3 Conceptual Gaps (The Work to Do)

| Gap | What's Missing | Impact |
|-----|---------------|--------|
| **No explicit parent-child relationship** | Neither set claims the other as a companion, source, or implementation | Readers can't construct the hierarchy |
| **No shared glossary** | "Coherence markers" ≠ "Level 1 principles" even though they serve the same role | Readers may build parallel systems instead of one integrated system |
| **DCT lacks AI/automation guidance** | The toolkit predates the CSP's AI-ready approach | A gap the CSP fills, but without attribution |
| **CSP lacks theoretical grounding** | The playbook jumps straight to implementation without explaining the "why" | Teams using CSP alone may apply rules mechanically — exactly the failure Campbell warns about |
| **No shared measurement framework** | DCT measures coherence outcomes; CSP measures operational efficiency | Teams can't tell if their efficient operations are producing coherent content |
| **CSP scope is narrow** | Only error messages get deep pattern anatomy treatment | The other 5 DCT patterns (Feature Intro, Onboarding, Help, Confirmation, Empty State) have no finserv equivalent |

### 3.4 Coherence Score

| Coherence Dimension | Score (1-5) | Notes |
|--------------------|-------------|-------|
| Conceptual compatibility | 5 | No contradictions; deeply complementary |
| Unified purpose | 3 | Both serve content quality, but one is universal, one is domain-specific |
| Reader can construct relationship | 2 | Only with significant prior knowledge |
| Actionable as a combined system | 2 | Requires substantial bridging work |
| **Overall Coherence** | **3.0** | The unity is real but buried — readers have to excavate it |

---

## Part 4: Specific Findings & Recommendations

### Finding 1: The Arbitration Conflict (Critical)

**The problem:** Both document sets claim to provide the system for resolving content trade-offs, but they use different frameworks.

- DCT: Coherence Markers (5 dimensions) are the non-negotiables. Decision Framework Cards (7 cards) handle trade-offs.
- CSP: Principle Hierarchy (3 levels) is the non-negotiable. Context Matrix handles trade-offs.

A content designer in a regulated finserv environment would reasonably ask: "When I'm writing an error message, do I consult the Coherence Markers or the Principle Hierarchy? Are they the same thing? Do I need both?"

**Recommendation:** Create a bridging document that maps DCT coherence markers to CSP principle levels. The mapping is natural — DCT's "Trust" marker encompasses CSP's "Accuracy" principle; DCT's "Complexity Handling" maps to CSP's "Clarity" and "Efficiency." Make the hierarchy explicit: *Coherence markers define the relationship with users (strategic). Principle hierarchy defines content quality rules (tactical). Markers inform principles, not the other way around.*

### Finding 2: Error Message Pattern Duplication (High)

**The problem:** DCT Pattern 2 (Error Message) and CSP's Pattern Anatomy cover the same content type with overlapping but non-identical structures.

- DCT: Required = What happened + Impact + Recovery path. Contextual = Why, Technical details, Alternative paths, Support contact, Error code.
- CSP: Required = What happened + Recovery action. Conditional = Why, Impact, Support.

Notice: DCT makes "Impact" required; CSP makes it conditional. DCT doesn't include "Severity Indicator"; CSP does. These differences aren't wrong — CSP is adapting for a specific context — but they're undocumented.

**Recommendation:** The CSP's Pattern Anatomy should explicitly note that it's a regulated-finserv adaptation of the DCT's Error Message pattern, and flag where it departs (Impact moved to conditional because financial impact is often obvious from context; Severity Indicator added for compliance triage). Use the Variation Rationale Log format from DCT resource 06 to document these choices.

### Finding 3: The Missing Theory Layer in CSP (High)

**The problem:** The CSP opens with "This guidance provides the high-level steps and considerations for bridging our pattern libraries to systematic content operations." It never explains *why* these particular steps matter — no Campbell, no Gestalt, no cohesion-continuity-coherence chain.

This creates exactly the failure mode Campbell warns about: teams applying cohesive patterns mechanically ("we follow the YAML schema") without understanding the reader-constructed coherence they're trying to enable. Rules without theory produce compliance without quality.

**Recommendation:** Add a "Theoretical Foundations" section to the CSP README (or link to DCT resource 08). Even a 3-paragraph summary — "We structure content this way because of how readers construct meaning across touchpoints. Here's the chain: cohesion → continuity → coherence." — would transform the playbook from a rulebook into a thinking tool.

### Finding 4: Metrics Frameworks Are Complementary but Disconnected (Medium)

**The problem:** DCT's Coherence Metrics Canvas measures whether content *achieves coherence* (Brand recognition, Functional task completion, Value lift, Operational confidence). CSP's Metrics measure whether the *content system works* (Efficiency, Quality, Risk, Impact). These are leading and lagging indicators of the same goal, but neither references the other.

**Recommendation:** Create a unified metrics map showing: CSP's operational metrics (cycle time, pass rates, rework) are *leading indicators* of DCT's coherence outcomes (recognition, trust transfer, task completion). When your CSP metrics are green but your DCT metrics are red, you have an efficient system producing incoherent content. When both are green, you've achieved distributed coherence.

### Finding 5: Content Source Types Could Organize the CSP (Medium)

**The problem:** DCT resource 04 classifies content into four types (Core, Reference, Operational, Conversational) with different governance models. The CSP doesn't use this classification, but its content fits perfectly:

- Legal disclaimers, pricing, compliance statements = **Reference** content (centrally maintained, locally linked)
- Error messages, confirmations, notifications = **Operational** content (template-based, systematically generated)
- AI chatbot/tool responses = **Conversational** content (AI-guided with guardrails)
- Value propositions, brand messages = **Core** content (principle-driven, distributed creation)

**Recommendation:** Retroactively classify CSP content using DCT source types. This would immediately clarify governance expectations and make the CSP's operating model more systematic.

### Finding 6: Five DCT Patterns Lack Finserv Implementations (Low-Medium)

**The problem:** The CSP deeply elaborates the Error Message pattern but doesn't provide finserv-specific adaptations for Feature Introduction, Onboarding Step, Help/Documentation, Confirmation/Success, or Empty State.

**Recommendation:** Extend the CSP to include pattern anatomies for at least Confirmation/Success (critical in financial transactions) and Help/Documentation (critical for compliance-related self-service). These are the highest-value gaps given the regulated financial services context.

---

## Part 5: Synthesis

Think of these two document sets as a jazz musician's practice. The DCT is the music theory book — scales, chord progressions, the physics of harmony. The CSP is the band's chart for tonight's set — specific songs, specific arrangements, specific cues for the horn section. You need both, and the chart is better when the players understand the theory behind it.

Right now, the theory book and the chart sit on different music stands with no shared notation. A skilled player could work with both, but a new member of the ensemble would struggle to see they're part of the same performance.

### The Cohesion → Continuity → Coherence Chain for These Documents

**Cohesion (what to design):** Shared terminology, cross-references, a bridging document that maps DCT concepts to CSP implementations.

**Continuity (what readers will feel):** A smooth path from "why does coherence work this way?" (DCT 08) to "how do I apply it in finserv?" (CSP) to "what are the specific rules?" (CSP AI-Ready Rules) to "how do I measure success?" (DCT 05 + CSP Metrics).

**Coherence (what readers will construct):** The understanding that principled variation — not enforced uniformity — is how content teams scale quality. And that this specific playbook is one instantiation of a universal framework they can adapt as their domain evolves.

### Priority Actions

1. **Create a bridge document** mapping DCT concepts → CSP implementations (addresses Findings 1, 2, 3, 5)
2. **Add theory grounding** to CSP README (addresses Finding 3)
3. **Unify the metrics story** with a combined leading/lagging indicator map (addresses Finding 4)
4. **Extend CSP** with Confirmation and Help pattern anatomies (addresses Finding 6)

---

*Audit conducted using Campbell's coherence framework as applied in the Distributed Coherence Toolkit (Resource 08). For the theoretical foundations behind this analysis, see 08-campbell-theoretical-foundations.md.*
