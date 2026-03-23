# Theoretical Foundations: Coherence, Continuity, and Cohesion

## What This Is

A theoretical grounding for the Distributed Coherence Toolkit, drawn from Kim Sydow Campbell's *Coherence, Continuity, and Cohesion: Theoretical Foundations for Document Design*. While the rest of this toolkit focuses on **what to do**, this resource explains **why it works**—giving teams a shared mental model for understanding coherence at a deeper level.

**Why this matters:** Without theory, content decisions become arbitrary preferences. With it, teams can reason from first principles when the framework cards and patterns don't quite cover a situation.

**Time to read:** 15-20 minutes
**Who benefits most:** Content strategists, UX writers, design system leads, anyone who needs to explain *why* coherence works the way it does

---

## The Core Insight

Campbell's central argument: humans use the **same cognitive principles** to make sense of visual scenes, musical passages, and documents. The Gestalt principles that explain why we see a constellation instead of scattered stars also explain why we experience a website as "one thing" or "a mess."

Think of it like music. A jazz quartet can improvise freely—different instruments, different notes, different rhythms—and still sound like a single piece. That's not because they're playing the same notes. It's because they share key signatures, rhythmic patterns, and listening habits that create **felt unity** even through variation. That's distributed coherence in action, and Campbell's framework explains the cognitive machinery behind it.

---

## Three Concepts, One Chain

Campbell distinguishes three related but different things. Getting the distinction right matters because each one points to a different kind of work:

### Cohesion → Continuity → Coherence

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│    COHESION      │     │   CONTINUITY    │     │   COHERENCE     │
│                  │────▶│                 │────▶│                 │
│  What you design │     │  What users     │     │  What users     │
│                  │     │  feel            │     │  construct      │
└─────────────────┘     └─────────────────┘     └─────────────────┘
  Producer's tools        Perceptual flow         Reader's meaning
```

### Cohesion (what you design)

The pattern of **formal links** that signal relationships among content elements. These aren't just words—they include typography, layout, color, timing, sound, spacing, and interaction patterns.

Cohesion is the part you control directly. When you choose consistent heading styles, use parallel syntax in a feature list, or place related content near each other on a page, you're designing cohesion.

**Toolkit connection:** The Adaptive Content Patterns (02) and Content Principle Cards (07) are cohesion tools—they specify the formal patterns that link content across touchpoints.

### Continuity (what users feel)

The experienced **smoothness or ongoingness** that makes content feel like a single evolving thing rather than disconnected pieces. It's the perceptual result of well-designed cohesion.

Continuity is what users mean when they say a product "flows well" or an experience "makes sense." It's not a property of the content itself—it's what happens in the reader's perception when cohesive patterns do their job.

**Toolkit connection:** The Coherence Metrics Canvas (05) measures continuity through proxies like cross-channel recognition, task completion across channels, and voice consistency perception.

### Coherence (what users construct)

The reader's sense that a set of content elements forms a **unified, meaningful whole**. This is the end goal—but it's constructed by the reader, not embedded in the content.

A crucial implication: content can be highly cohesive (lots of formal links) but fail to be coherent if those links point toward irrelevant or confusing relationships. And content with relatively few explicit cohesive markers can still be coherent if readers can infer strong relationships from context.

**Toolkit connection:** The Coherence Markers Worksheet (01) defines the deeper values (user agency, complexity handling, trust) that help readers construct coherence—even when surface-level content varies significantly.

---

## Gestalt Principles as Design Levers

Campbell borrows from Gestalt psychology to explain *how* cohesion works. These aren't abstract theory—they're concrete principles you can use to audit and improve content systems.

### Proximity

**Perceptual claim:** Items close together are perceived as belonging together.

**In content design:**
- Group related content in paragraphs and sections—physical closeness signals conceptual closeness
- Use white space to separate unrelated content and cluster related content
- Keep headings close to the content they govern (not floating equidistant between sections)
- In cross-channel experiences, temporal proximity matters too—a follow-up email that arrives while the experience is fresh feels connected; one that arrives two weeks later feels disconnected

**Audit question:** *Are related content elements physically (or temporally) close to each other? Are unrelated elements clearly separated?*

### Similarity

**Perceptual claim:** Similar elements (shape, color, size, form) are grouped as a unit.

**In content design:**
- Use consistent typography and styling for content that plays the same role (all H2s, all warnings, all CTAs)
- Use parallel syntax and repeated lexical patterns for comparable items (feature lists, navigation labels, error messages)
- Apply consistent iconography or color coding for recurring concepts
- Across channels: similar structural patterns signal "same family" even when words differ

**Audit question:** *Do elements that serve the same purpose look and sound alike? Do elements that serve different purposes look and sound different?*

### Continuation (Good Continuation)

**Perceptual claim:** The eye (and mind) prefers continuous paths and smooth trajectories.

**In content design:**
- Arrange content so the reading/interaction path is clear and predictable
- Use structural repetition (section templates, pattern-based page types) to create a sense of an ongoing line of discourse
- Design transitions so users feel they're following a path, not jumping between islands
- Cross-channel: when a user moves from email to app to help doc, the conceptual thread should feel continuous

**Audit question:** *Does the user's path through this content (or across touchpoints) feel like following a trail or like teleporting between disconnected rooms?*

### Reinforcement and Conflict

Campbell adds a critical dynamic: cohesive cues can **reinforce** or **conflict** with each other.

**Reinforcement** happens when multiple cues (visual, verbal, structural) support the same grouping. A section header, a visual divider, a topic shift, and a change in tone all happening at the same boundary—that's reinforcement. It makes the structure unmistakable.

**Conflict** happens when cues pull in different directions. A header says "Getting Started" but the content discusses advanced configuration. The visual grouping puts two unrelated items together. The tone shifts mid-paragraph for no apparent reason. Conflict doesn't just reduce coherence—it actively confuses.

**Audit question:** *Are visual, verbal, and structural cues all telling the same story about what goes with what? Or are they sending mixed signals?*

---

## Local vs. Global Cohesion

Campbell distinguishes between two scales of cohesive work:

### Local Cohesion

Small-scale, immediate links: sentence-to-sentence flow, adjacent visual elements, neighboring screens in a flow.

- Driven by proximity, similarity, and short-range reference (pronouns, echoed terms)
- This is the "does this paragraph hold together?" level
- Most visible to users—local cohesion failures create immediate friction

### Global Cohesion

Larger patterns that shape the whole discourse: consistent structure across sections, recurring motifs, the overall organizational logic.

- Emerges from how local cohesive patterns accumulate and interact
- This is the "does this whole experience hold together?" level
- Less immediately visible but determines whether the overall experience feels unified or fragmented

**The interaction matters.** Strong local cohesion with weak global cohesion creates content that reads well sentence-by-sentence but feels like a collection of loosely related parts. Strong global cohesion with weak local cohesion creates an experience with good overall structure but jarring moment-to-moment transitions.

**Toolkit connection:** The Content Source Types Matrix (04) operates at the global cohesion level—governance structures that maintain coherence across the whole content ecosystem. The Adaptive Content Patterns (02) operate at both levels—required elements create global consistency while adaptation guidance manages local cohesion within each variant.

---

## Coherence Is Reader-Constructed

This is Campbell's most important practical insight: **coherence is not a property of text alone; it is a property of interpretation.**

Coherence depends on:
- **Reader goals and tasks** — A user troubleshooting an error needs different connections than one browsing features
- **Background knowledge and expectations** — An expert fills in gaps that a novice can't
- **Discourse community conventions** — Technical writers, marketers, and legal teams have different coherence expectations

### Design Implication

**You design cohesion; readers construct coherence. Continuity is where the two meet.**

This means you can't guarantee coherence by controlling content alone. What you *can* do is design cohesive patterns that make coherence construction as easy as possible for your target readers in their expected contexts. That's precisely what the Distributed Coherence Toolkit is built to do.

### When Cohesion and Coherence Diverge

Two failure modes to watch for:

1. **High cohesion, low coherence:** Content with lots of formal links (consistent styling, repeated terms, parallel structure) that nonetheless doesn't "add up" for the reader. This happens when cohesive patterns are applied mechanically without understanding the relationships they're supposed to signal. *Looks unified, feels meaningless.*

2. **Low cohesion, high coherence:** Content with few explicit formal links that still makes sense to readers because they bring strong context, shared knowledge, or clear expectations. This works for expert audiences but fails for newcomers. *Feels right if you already get it; impenetrable if you don't.*

The sweet spot is cohesive patterns that match the real conceptual relationships your audience needs to construct meaning.

---

## Connecting Campbell to the Toolkit

| Toolkit Resource | Campbell Concept | How They Connect |
|------------------|-----------------|------------------|
| 01 Coherence Markers | Coherence (reader-constructed) | Markers define the deep relationships readers should construct across touchpoints |
| 02 Adaptive Content Patterns | Cohesion (both local and global) | Patterns specify the formal links that create continuity within and across variants |
| 03 Decision Framework Cards | Cohesion design choices | Each card navigates a tension in how to deploy cohesive cues |
| 04 Content Source Types | Global cohesion + governance | Different source types need different cohesion strategies |
| 05 Coherence Metrics | Continuity measurement | Metrics operationalize the felt flow that sits between cohesion and coherence |
| 06 Variation Rationale Log | Reinforcement vs. conflict | Logs document when and why cohesive patterns intentionally diverge |
| 07 Content Principle Cards | Cohesion patterns (local) | Cards provide the specific formal patterns that produce continuity |

---

## Summary: The Working Formula

```
Cohesion (designable patterns)
    → Continuity (felt flow)
        → Coherence (felt unity)
```

You design cohesion through formal links—linguistic, visual, structural, temporal. Readers experience continuity when those patterns create smooth, predictable flow. Readers construct coherence when that continuity, combined with their own goals and knowledge, adds up to a unified whole.

Distributed coherence works because it operates at the right level: not enforcing identical cohesion (which breaks across contexts) but ensuring the *principles* behind cohesive choices remain consistent—so that readers construct the same coherence regardless of which touchpoint they encounter.

---

## Further Reading

- Campbell, K. S. (1995). *Coherence, Continuity, and Cohesion: Theoretical Foundations for Document Design.* Lawrence Erlbaum Associates.
- The original article on which these Gestalt principles are further applied: "[Designing for Distributed Coherence](https://bit.ly/design-coherence)" by Scott Pierce

---

*Part of the Distributed Coherence Toolkit by Scott Pierce / Good at Bingo*
