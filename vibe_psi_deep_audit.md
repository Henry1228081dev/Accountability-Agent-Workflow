# 🔬 Vibe-PSI Deep Audit Report
### Evidence-Backed Analysis of PRD Generation Quality

> **Research conducted:** 8 search threads, 4 full source reads, 40+ citations
> **Audience confirmed:** Startup / indie founders — fast-moving, pre-PMF
> **Skill intent:** Unified replacement for vibe-prd + vibe-research — idea → engineering spec

---

## PART 1: PRD BEST PRACTICES — EVIDENCE SYNTHESIS

*What does the industry actually say a PRD should be and do? This is the benchmark I'm scoring against.*

---

### 1.1 The Modern Definition of a PRD

Research across Atlassian, Lenny Rachitsky, Marty Cagan, and ProductSchool converges on a consistent modern definition:

> A PRD is a **living alignment artifact** — not a static specification. Its job is to align stakeholders on the **Why** and **What**, while leaving room for engineering and design to decide the **How**.
> — Atlassian, 2024; Lenny's Newsletter

**What this means for vibe-psi:**
The skill positions itself as a gated, multi-phase research document generator. That's fine — but each phase output must be a *living*, readable artifact, not an academic evidence log. The current PRD template trends toward bureaucratic over-documentation.

**Evidence:**
> *"If a note on a whiteboard or a brief Notion doc gets the job done, that is your PRD. Don't create bureaucracy for the sake of it."*
> — prodmgmt.world

> *"Marty Cagan warns against PRDs that simply provide requirements to engineers without collaboration, as this 'neuters' the engineering team."*
> — aakashg.com

---

### 1.2 The Universally Agreed Mandatory Sections

Across Lenny Rachitsky's 1-Pager, Atlassian's PRD guide, ProductSchool, Intercom/Asana public templates, and inflectra.com, **the following 8 sections are considered non-negotiable for any startup PRD**:

| # | Section | Consensus Strength | Source |
|---|---------|-------------------|--------|
| 1 | **Problem Statement** | 🔴 Unanimous | Lenny, Cagan, Atlassian, all |
| 2 | **Target User / Persona** | 🔴 Unanimous | Lenny, Atlassian, ProductSchool |
| 3 | **Success Metrics** | 🔴 Unanimous | All sources; SMART + OKR-linked |
| 4 | **Non-Goals (Out of Scope)** | 🔴 Near-unanimous | Lenny specifically highlights; Atlassian, prodmgmt.world |
| 5 | **MVP Features / Requirements** | 🔴 Unanimous | All sources |
| 6 | **User Journey / Flow** | 🟡 Strong majority | Lenny, Atlassian, ProductSchool |
| 7 | **Risks & Dependencies** | 🟡 Strong majority | Atlassian, inflectra.com, perforce.com |
| 8 | **Definition of Done / Launch Checklist** | 🟡 Strong majority | prd-studio.com, Atlassian |

**The sections NOT considered mandatory for lean startup PRDs:**
- Full evidence ledgers
- Fact-checker subagent protocols
- 10+ source requirements before writing anything
- 4 HTML prototype files
- Alignment-checker subagent passes

These are enterprise-level governance layers. They are not wrong — but they are mis-targeted for indie founders.

---

### 1.3 What Lenny Rachitsky Actually Says

Lenny's 1-Pager framework (sourced from lennysnewsletter.com, confirmed via atlassian.com reference) contains exactly **7 sections**:

1. Description (1 paragraph summary)
2. Problem Statement (the pain point)
3. Why (evidence it's real — *"data, user feedback"*)
4. Success Criteria (measurable)
5. Audience (who specifically)
6. What (the solution — with "just enough direction")
7. **Non-Goals** (explicitly stated)

**Critical Lenny quote:**
> *"Keep returning to the Problem section during design reviews or stakeholder updates to ensure you haven't lost sight of the original goal."*

This is the spirit of what vibe-psi's Alignment-Checker is trying to do — but Lenny does it with a single note in the PRD, not a subagent ceremony.

---

### 1.4 The 5 Whys — Strengths AND Documented Limitations

**Strengths (why vibe-psi using it is correct):**
- Excellent for linear problem diagnosis
- Forces founders past surface symptoms
- Research confirms: *"If you cannot articulate the problem, you should not be building the solution"* — atlassian.com

**Documented limitations the skill doesn't mention:**
From imd.org, infoq.com, techvzero.com, flevy.com:

> *"The 5 Whys assumes a single linear root cause. In complex startup environments, problems are a 'web of interrelated factors.'"* — flevy.com

> *"Two people can perform the same 5 Whys analysis and arrive at entirely different root causes."* — infoq.com

> *"It cannot help you discover information you do not already possess."* — taproot.com

> *"A common mistake is identifying a root cause and assuming it is correct without testing or validation."* — qualitygurus.com

**Implication for vibe-psi:** The 5 Whys is a good start but treating its output as *truth* without validation is a known failure mode. The skill treats the 5th Why as a verified root cause — it should be labeled as a *hypothesis* to test.

---

### 1.5 User Stories vs. Job Stories — What the Research Recommends

**Research finding (sivoinsights.com, jtbd.info, agileseekers.com):**

Modern PM practice recommends using **both** — in sequence:
1. **JTBD Job Story first** (discovery): *"When [situation], I want to [motivation], so I can [outcome]"* → defines the *Why*
2. **User Story second** (delivery): *"As a [role], I want [feature], so that [benefit]"* → defines the *What*

**vibe-psi only uses User Stories.** This means it skips the outcome-oriented framing that would make the PRD more resilient to scope creep.

---

### 1.6 Amazon's PR/FAQ vs. PRD

Research (medium.com, theprfaq.com, koji.so) is clear:

> *"If you are still figuring out what to build, write a PR/FAQ. If you know what to build and need to get it done, write a PRD."*

**Implication for vibe-psi:** The skill starts writing a PRD at Phase 2, but the user may still be in PR/FAQ territory (still validating the solution). The skill has no concept of "you're not ready for a PRD yet." This is a real gap.

---

### 1.7 AI PRD Skills — What Makes Them Good

Research (chatprd.ai, replit.com, prodmgmt.world, launchdarkly.com) on AI PRD generation tools in 2024–2026:

The best AI PRD tools share:
1. **Structured output with clear machine-readable headers** — so AI coding agents can execute against them
2. **Few-shot examples** embedded in the skill
3. **Explicit non-functional requirements** (performance, security, accessibility)
4. **Iterative refinement loop** — not a one-shot output
5. **Problem-first forcing function** — blocks solution writing until problem is validated

vibe-psi does #4 and #5 well. It struggles with #1 (output is complex and verbose) and completely misses #2 (no examples of good vs bad PRD sections to reference).

---

## PART 2: DEEP AUDIT — SECTION BY SECTION

---

### 2.1 SKILL HEADER & DESCRIPTION

**Rating: 78/100 — B+**

```yaml
name: vibe-psi
description: >
  Full cooperative PSI Product Engineering workflow: from raw idea to PRD and engineering spec.
  Use when the user mentions building a project, wants to validate an idea...
```

**✅ What works:**
- Trigger keywords are comprehensive and well-chosen
- Description accurately reflects the scope

**❌ What's missing:**
- No indication this *replaces* vibe-prd + vibe-research (creates confusion)
- No version or changelog field (contradicts the "living document" philosophy it preaches)
- `allowed-tools: Read, Write, Glob, Grep, WebSearch` — **missing `WebFetch`**. The skill's Global Research Protocol requires opening and reading source pages, but without WebFetch the agent can only summarize search results. This creates a broken promise at the foundation of the research protocol.

**Evidence:**
> *"Search-result summaries are not evidence. Open/read the underlying pages."* — the skill's own Non-Negotiable Operating Contract

If WebFetch isn't listed in allowed-tools, that rule is unenforceable.

---

### 2.2 NON-NEGOTIABLE OPERATING CONTRACT

**Rating: 85/100 — A-**

```
- Treat this as a gated research and interview workflow, not a PRD generator.
- Search-result summaries are not evidence.
- Keep a visible evidence ledger...
- Do not write docs/research-*, docs/PRD-*, prototypes... until the current phase's required 
  questions, research ledger, and approval gate are complete.
```

**✅ What works:**
- The core principle is correct and matches research: *"Never rush from raw idea to confident planning after only one broad search."*
- Evidence ledger requirement is PM-grade discipline
- The failure mode identification (*"rushing after only one broad search"*) is exactly what the research literature identifies as PRD's #1 anti-pattern

**❌ What's missing:**
- No mention of what happens when the user's idea fails validation. What if the 5 Whys reveals there's no real problem? The contract has no "kill the idea" path.
- The contract doesn't mention that the 5 Whys output is a *hypothesis*, not a verified truth (see limitation research above)

---

### 2.3 STEP 0: ORIENT YOURSELF

**Rating: 90/100 — A**

The file-check logic is excellent:
```
- docs/research-*.md → Phase 1 done
- docs/PRD-*-MVP.md → Phase 2 + 3 done
- docs/TechDesign-*-MVP.md → Phase 4 done
- AGENTS.md in root → Build phase configured
```

**✅ What works:**
- Resume logic is correct and rarely found in competing tools
- The PSI persona introduction is sharp and appropriately antagonistic for pre-PMF founders

**❌ Minor issue:**
- No check for partial phase completion. What if research.md exists but is empty or incomplete? The logic is binary when it should be content-aware.

---

### 2.4 GLOBAL RESEARCH PROTOCOL

**Rating: 70/100 — B-**

```
- For normal interview turns, run at least 3 targeted searches and open/read at least 3 relevant sources
- For phase outputs, use at least 10 opened/read sources across at least 4 distinct source types
- Never substitute one search engine summary for source reading
```

**✅ What works:**
- The 10-source minimum for phase outputs sets a meaningful research bar
- Source type diversity requirement (academic, GitHub, industry reports, forums, etc.) is correct methodology
- Evidence ledger format is strong

**❌ Critical gaps:**

**Gap 1: Tool vs. source confusion**
The protocol says "open/read" sources, but `WebFetch` isn't in allowed-tools. The agent will summarize search snippets and call it "read." This gap silently undermines the entire research foundation.

**Gap 2: Source quality hierarchy**
The protocol lists 7 source types with no priority ranking. A GitHub README is not equivalent to a peer-reviewed study. For a startup PRD, the actual hierarchy should be:
1. User complaints (Reddit, G2, Product Hunt reviews) — primary evidence of real pain
2. Competitor pricing/feature pages — primary market data
3. Industry reports with methodology — validated market size
4. Academic papers — domain depth
5. GitHub repos — technical feasibility
6. Case studies — comparable outcomes
7. General blog posts — context only, not evidence

**Gap 3: No validation step for conflicting sources**
The protocol doesn't handle the case where sources contradict each other. What happens when one report says the market is $5B and another says $500M?

**Evidence:**
> *"Ensure every link in your 'Why' chain is supported by observable data — logs, user feedback, or metrics — rather than assumptions."* — qualitygurus.com on 5 Whys best practices

---

### 2.5 PHASE 1: PROBLEM DISCOVERY

**Rating: 82/100 — B+**

**✅ What works (strong):**
- One-question-at-a-time interview loop is correct for deep discovery
- 5 Whys structure with branching (each Why answered before moving on) is methodologically sound
- Requiring search of Reddit/G2/Product Hunt *before* asking questions is exactly right
- "Back-and-Forth Discussion" protocol before locking answers prevents premature closure

**❌ Critical gaps:**

**Gap 1: The 5 Whys is presented as truth-generating, not hypothesis-generating**

The skill never instructs the agent to label the 5th Why as a *hypothesis to validate*. Research is clear this is a known failure mode:
> *"A common, critical mistake is identifying a 'root cause' and assuming it is correct without testing or validation."* — qualitygurus.com

The Phase 1 output should always include: *"⚠️ The root cause identified above is a hypothesis. Validate by [specific method] before Phase 2."*

**Gap 2: No JTBD Job Story in Phase 1 output**

The research output template uses a standard user journey narrative, but misses the more powerful **Job Story format**:
> *"When [situation], I want to [motivation], so I can [outcome]"* — jtbd.info

This format is more discoverable, more testable, and more resistant to solution-jumping than the current narrative format.

**Gap 3: Questions 10 and 11 are weak ("What have they done right/wrong?")**

These questions ask the user to evaluate competitors — but the user probably doesn't know the answer well enough. These should be research-first questions where the agent *shows* the user competitor reviews from G2/Capterra and asks them to react, not just asks the user to self-report.

**Gap 4: Research document template has a structural problem**

The `docs/research-[AppName].md` template ends with:
```markdown
## Verdict
Worth building because: [1-2 sentences]
```

This verdict framing is problematic. Research may show the idea is NOT worth building. The template has no "Not worth building" path. A PRD skill aimed at pre-PMF founders *must* have a kill path, because the most valuable outcome for a bad idea is to discover it's bad before building.

**Evidence:**
> *"The biggest risk for a startup is building something nobody wants. The PR/FAQ forces you to articulate customer value *before* writing a single line of code."* — koji.so

---

### 2.6 PHASE 2: SOLUTION VALIDATION

**Rating: 68/100 — C+**

This is the weakest research phase and where the PRD output is the most problematic.

**✅ What works:**
- 19 questions covering platform, cost, metrics, timeline, risks
- Verification echo before writing is excellent practice
- Research Depth Matrix is a thoughtful addition

**❌ Critical Gap 1: The PRD Template is Missing Core Sections**

This is the main audit finding. Here is a precise gap analysis of the current PRD template vs. industry standard:

| Section | In PRD Template? | Industry Standard Says | Severity |
|---------|:---:|---|---|
| Problem Statement | ✅ | Required | — |
| Root Cause Mapping | ✅ | Nice to have for startups | — |
| Target Audience | ✅ | Required | — |
| User Journey | ✅ | Required | — |
| Success Metrics | ✅ | Required | — |
| Risk Assessment | ✅ | Required | — |
| Business Viability | ✅ | Required for funded startups | — |
| **Non-Goals (Out of Scope)** | ❌ MISSING | **Required** — Lenny, Atlassian, all | 🔴 Critical |
| **Assumptions & Open Questions** | ❌ MISSING | **Required** for honest PRDs | 🔴 Critical |
| **"Why Now?"** | ❌ MISSING | Required for pre-PMF | 🔴 Critical |
| **Edge Cases & Error States** | ❌ MISSING | Required (Atlassian, prd-studio.com) | 🟠 Major |
| **Document Header (version, status, date)** | ❌ MISSING | Required for "living document" | 🟠 Major |
| **Competitive Advantage (specific)** | ✅ Listed | Required — but implementation is weak | 🟡 Minor |
| **JTBD Job Story** | ❌ MISSING | Recommended by 2024+ PM research | 🟡 Minor |
| **Non-functional Requirements** | ⚠️ Partial | Required (performance, security, a11y) | 🟡 Minor |

**Non-Goals is the most critical missing section.** Every single source agrees it's the #1 scope creep prevention tool, explicitly named by Lenny Rachitsky:
> *"Non-Goals: Explicitly stating what you are not solving to prevent scope creep."* — prodmgmt.world on Lenny's template

The current PRD template has *no Non-Goals section at all.*

**❌ Critical Gap 2: 19 Questions is Too Many for Phase 2**

Research (prodmgmt.world, Medium) is unambiguous:
> *"If it feels like an essay, it's too long. Treat it as a one-pager."*

19 questions in a single phase before a single word of PRD is written will cause user drop-off. The most important 8 are:
1. What is your proposed solution? (one sentence)
2. Why does this address the root cause?
3. Who specifically will use it?
4. What is the launch goal? (concrete, measurable)
5. What are the 3 must-have features?
6. What's the primary success metric?
7. What's your timeline and budget?
8. What are the top 3 risks?

Questions 9–19 are either derivable from the above or better suited to Phase 3.

**❌ Critical Gap 3: Success Metrics Are Not SMART**

The current template asks for:
```markdown
- **Primary metric:** [Metric + 30-day and/or 90-day target]
- **Guardrail metric 1:** [Metric + target]
- **Guardrail metric 2:** [Metric + target]
```

This is good in structure but the skill doesn't enforce SMART criteria. Research (scrumalliance.org, atlassian.com) is clear:
- Bad: *"increase user engagement"*
- Good: *"daily active users reach 100 within 30 days of launch, measured by Posthog"*

The skill should include a SMART validation step for every metric the user proposes.

**❌ Critical Gap 4: Acceptance Criteria Format Is Weak**

The MVP Feature Requirements table uses:
```
| Acceptance Criteria | [3-5 testable bullets] |
```

The research-backed standard format is Given-When-Then (scrumalliance.org, geeksforgeeks.org):
- *"Given [state], When [action], Then [expected outcome]"*

This format is measurable, testable, and unambiguous. The current format allows vague bullets like "feature works correctly" to slip through.

---

### 2.7 PHASE 3: FEATURE FUNNEL + HTML PROTOTYPES

**Rating: 65/100 — C+**

**✅ What works:**
- Feature ideation → primary/secondary split is correct lean product methodology
- V2 lockout ("Intentionally Deferred") prevents scope creep
- The Alignment-Checker concept addresses a real problem

**❌ Critical Gap 1: HTML Prototypes Are Gating the PRD**

This is an architectural error. The current Phase 3 says:
```
MVP Feature Requirements — Finalized in Phase 3 Feature Funnel. 
Do not invent this section before Phase 3 approval.
```

This means the PRD document (started in Phase 2) cannot be completed until the user approves HTML prototypes. A PRD is a *requirements document* — it should not be blocked on visual design artifacts.

**Research evidence:**
> *"The PRD's job is to define WHAT to build, not to visually mock up HOW it looks."*
> — prodmgmt.world

Prototypes belong in a design phase, not inside PRD generation. The fix: make prototypes optional (offer them, don't require them to close the PRD).

**❌ Critical Gap 2: Feature Acceptance Criteria Defined Too Late**

Acceptance criteria per feature first appears in Phase 3. But in industry practice, feature acceptance criteria belongs in the PRD core (Phase 2 output). Having it come later means:
- The PRD sent after Phase 2 is incomplete
- Fact-checkers and alignment-checkers in Phase 2 are reviewing an incomplete document

---

### 2.8 PHASE 4: ENGINEERING SPEC

**Rating: 76/100 — B**

**✅ What works:**
- Database schema in SQL is excellent — gives AI coding agents something concrete to execute
- API endpoint table is well-structured
- Environment variables checklist is practical
- Monthly cost estimate with real pricing links is rare and valuable

**❌ Gaps:**

**Gap 1: No non-functional requirements section**
Research (perforce.com, inflectra.com) is clear that non-functional requirements (NFRs) are mandatory in any production spec:
- Performance: *"Page load ≤ 2.5s"*
- Security: *"All API endpoints require JWT auth"*
- Accessibility: *"WCAG 2.1 AA minimum"*
- Scalability: *"Must handle 1000 concurrent users without degradation"*

The current template has none of this.

**Gap 2: No deployment/CI checklist**
The tech spec covers setup but not deployment. For indie founders, this is critical: how does the first production deploy happen?

**Gap 3: "Run `npx -y [framework]@latest --help` first" is good but incomplete**
The instruction to check the `--help` flag is smart, but doesn't address the common failure case where the framework's CLI interface has changed between the time the skill was written and when the user runs it.

---

### 2.9 PHASE 5: AGENTS.MD BUILD PLAN

**Rating: 82/100 — B+**

**✅ What works:**
- Phased task structure (Foundation → Core Features → Polish) is correct
- "Done when:" gates for each phase are excellent
- Explicit V2 lockout rule: *"If a feature doesn't appear in the V1 list, it's V2. Do not build it."*
- "One task at a time. Test after every feature before moving on." is good AI agent discipline

**❌ Gaps:**

**Gap 1: No monitoring/observability section**
After launch, how does the founder know if the primary success metric is being hit? There's no "instrument your metrics" task in Phase 3.

**Gap 2: No rollback plan**
For indie founders deploying to production for the first time, a rollback strategy is critical but absent.

---

### 2.10 FACT-CHECKER & ALIGNMENT-CHECKER PROTOCOLS

**Rating: 60/100 — D+**

**The concept is correct. The implementation is impractical for the target audience.**

**✅ What the research supports:**
Scope creep is a real, documented PRD failure mode:
> *"Treating the PRD as a catch-all for every stakeholder idea leads to feature bloat — a Frankenstein product that solves no problem particularly well."* — smartwareadvisors.com

The Alignment-Checker is conceptually correct for preventing this.

**❌ What research does NOT support:**

1. **Subagent ceremonies for solo indie founders**
These protocols require the user to explicitly invoke separate subagents. An indie founder working solo has no team to assign to these roles. The protocols assume a collaborative team context that doesn't exist for the target audience.

2. **Fact-checking every source link**
For a pre-PMF founder who just needs to know if their idea is worth pursuing, verifying every source URL is overkill that adds hours of friction.

3. **The `❌ [FACT CHECK FAILED]` block pattern**
Injecting failure blocks into documents and then requiring the main agent to "fix and remove the blocks" is a complex multi-agent orchestration pattern that will frequently break or confuse users.

**The fix:** Inline fact-check indicators in the document itself. One simple flag: mark any claim not backed by an opened source as `[UNVERIFIED]` rather than spawning a subagent.

---

### 2.11 INTERVIEW STYLE — ONE QUESTION AT A TIME

**Rating: 80/100 for product methodology / 0/100 for system compatibility**

**Methodologically correct:**
> *"Ask questions naturally in the chat as a co-founder would. NEVER batch questions."*

Product research supports this. Deep discovery requires the user's answer to Q1 to shape Q2. Batching prevents this.

**System incompatible:**

This directly contradicts the user's own `AGENTS.md` rule:
> *"NEVER ask questions one at a time. Always batch ALL clarifying or discovery questions into a single message. Violation of this rule is a critical failure."*

There is no `⚠️ SKILL OVERRIDE` declaration in the skill. Without it, any agent following `AGENTS.md` will batch the interview questions and destroy Phase 1's methodology.

**This is the most concrete actionable fix needed in the skill.**

---

## PART 3: THE GOLD STANDARD PRD FOR INDIE FOUNDERS

*Synthesized from: Lenny Rachitsky, Atlassian, Marty Cagan, prodmgmt.world, prd-studio.com, inflectra.com, Intercom/Asana templates*

```markdown
# PRD: [ProductName] — MVP
**Version:** 1.0  |  **Status:** Draft  |  **Updated:** [Date]
**Owner:** [Name]  |  **Launch Target:** [Date]

---

## Document Health
| Check | Status |
|-------|--------|
| Problem validated with user evidence | ✅ / ❌ |
| Non-goals defined | ✅ / ❌ |
| Success metrics are SMART | ✅ / ❌ |
| Assumptions labeled | ✅ / ❌ |
| Root cause is hypothesis (not fact) | ✅ / ❌ |

---

## 1. Problem Statement
> In one paragraph: The specific pain. Who has it. How often. What it costs them.
> Must include at least one sourced data point. Label unverified claims as [UNVERIFIED].

**Root Cause Hypothesis (5 Whys — validate before building):**
| Why | Answer | Source / Basis |
|-----|--------|----------------|
| 1st Why | ... | [User quote / data] |
| 2nd Why | ... | [User quote / data] |
| 3rd Why | ... | [User quote / data] |
| 4th Why | ... | [User quote / data] |
| Root Cause (hypothesis) | ... | [Source] |

⚠️ The above root cause is a hypothesis. Validate by: [customer interview / A/B test / user observation]

---

## 2. Why Now?
> One paragraph: What changed that makes this the right moment to build this?
> (Market shift, technology enablement, competitor exit, regulatory change, etc.)

---

## 3. Target User
- **Who exactly:** [Specific — "bootstrapped SaaS founder, <$5k MRR, using Stripe" not "developer"]
- **Job Story:** *"When [situation], I want to [motivation], so I can [outcome]"*
- **Where they are:** [Reddit/r/X, IndieHackers, HN, Discord server X, etc.]
- **Current solution:** [What they use today and why it's failing them]

---

## 4. Solution
> One paragraph. What it is, how it works, and the specific mechanism by which it solves the root cause.

**Root Cause → Solution Mapping:**
| Root Cause (hypothesis) | How This Solution Directly Addresses It |
|------------------------|----------------------------------------|
| [From table above] | [Specific mechanism — not vague] |

---

## 5. User Journey
> "[Specific user type] has [problem]. They find [Product] via [specific entry point].
> They do [core action]. They get [specific value]. They return because [retention hook]."

---

## 6. MVP Features (Must-Have Only)

> ⚠️ If it's not in this table, it's not being built. No exceptions.

| Feature | Job Story | Acceptance Criteria (Given-When-Then) | Success Signal | Dependencies |
|---------|-----------|--------------------------------------|----------------|--------------|
| [Name] | When..., I want..., so I can... | Given [state], When [action], Then [outcome] | [Observable event/metric] | [What it needs] |

---

## 7. Non-Goals — Explicitly Out of Scope

> These are deliberate decisions. Building any of these in V1 = scope creep.
> Reference this list whenever a new feature request comes in.

- ❌ [Feature/Capability] — *Why deferred: [one line]*
- ❌ [Feature/Capability] — *Why deferred: [one line]*
- ❌ [Feature/Capability] — *Why deferred: [one line]*

---

## 8. Success Metrics (SMART)

| Metric | Target | Timeframe | Measurement Method |
|--------|--------|-----------|-------------------|
| **Primary:** [Metric] | [Number] | 30 days | [Tool/method] |
| **Guardrail 1:** [Metric] | ≥/≤ [threshold] | Ongoing | [Tool/method] |
| **Guardrail 2:** [Metric] | ≥/≤ [threshold] | Ongoing | [Tool/method] |

> **Qualitative signal:** [The specific user quote or behavior pattern that proves value]

---

## 9. Assumptions & Open Questions

> Label these honestly. [ASSUMPTION] = believed but unproven. [OPEN] = undecided.

- [ASSUMPTION] Users already have [X]
- [ASSUMPTION] Acquisition will come primarily via [channel]
- [OPEN] Whether to charge at launch — decision needed by [date]

---

## 10. Risks

| Risk | Type | Likelihood | Impact | MVP Mitigation |
|------|------|------------|--------|----------------|
| ... | Technical / Market / Execution / Safety | H/M/L | H/M/L | ... |

---

## 11. Edge Cases & Error States

> Must be designed for — not discovered in production.

- **If [user does X without completing Y first]:** Show [specific message/behavior]
- **If [API call fails]:** [Fallback behavior]
- **If [data is empty/missing]:** [Graceful empty state]

---

## 12. Business Viability

| Item | Detail | Source |
|------|--------|--------|
| Monthly cost at MVP (0–100 users) | $X/mo | [pricing page links] |
| Monthly cost at growth (1k users) | $X/mo | [pricing page links] |
| Monetization | [Freemium / $X/mo / one-time / etc.] | |
| Break-even | [Users or revenue needed] | |

---

## 13. Constraints

- **Platform:** [Web / Mobile / Both]
- **Timeline:** [Hard deadline or target]
- **Budget:** [Free tier / up to $X/mo]
- **Performance:** [e.g., "Page load < 2s on 4G"]
- **Security:** [e.g., "JWT auth on all endpoints"]
- **Accessibility:** [e.g., "WCAG 2.1 AA"]
- **Compliance:** [GDPR, HIPAA, etc. if applicable]

---

## 14. Definition of Done (Launch Checklist)

- [ ] Every must-have feature passes its Given-When-Then acceptance criteria
- [ ] Primary success metric is instrumented and measurable
- [ ] Core user journey works end-to-end without errors
- [ ] Non-goals have not been built
- [ ] Edge cases are handled (no broken states)
- [ ] Budget and timeline respected
- [ ] At least 3 real users have tested the core flow

---

## Appendix: Evidence Log

| Claim | Source | Type | Key Insight | Product Impact |
|-------|--------|------|-------------|----------------|
| [Claim] | [URL] | [Forum/Report/Review] | [What it says] | [How it affects the decision] |
```

---

## PART 4: RANKED RECOMMENDATIONS

### 🔴 CRITICAL — Fix These First (Break the Skill Without These)

**Fix 1: Add `⚠️ SKILL OVERRIDE` for interview style (Phase 1)**
```markdown
⚠️ SKILL OVERRIDE — Interview Mode Active:
This skill runs in single-question-at-a-time interview mode for Phase 1 and Phase 2.
This overrides the AGENTS.md batch-questions rule for the duration of the interview phases.
Resume batch mode after Phase 2 approval.
```

**Fix 2: Add Non-Goals section to PRD template (Phase 2 output)**
Insert after MVP Features:
```markdown
## Non-Goals — Explicitly Out of Scope
> These are deliberate decisions. If it's not in the Must-Have list, it's deferred.
- ❌ [Feature] — Why deferred: [reason]
```

**Fix 3: Add `WebFetch` to allowed-tools**
```yaml
allowed-tools: Read, Write, Glob, Grep, WebSearch, WebFetch
```
Without this, the "open/read sources" requirement in the research protocol is unenforceable.

**Fix 4: Label root cause as hypothesis**
In Phase 1 output, add:
```markdown
⚠️ Root Cause Hypothesis — validate before building by: [interview X users / run Y experiment]
```

---

### 🟠 MAJOR — Fix These for Phase 2 Quality

**Fix 5: Add Assumptions & Open Questions section to PRD template**

**Fix 6: Add "Why Now?" section to PRD template**

**Fix 7: Add Document Health header to PRD template (version, status, date)**

**Fix 8: Replace User Story format with JTBD Job Story in Phase 1 research output**
```
Job Story: "When [situation], I want to [motivation], so I can [outcome]"
```

**Fix 9: Replace acceptance criteria bullets with Given-When-Then format in Phase 3**
```
Given [state], When [action], Then [observable outcome]
```

**Fix 10: Add SMART validation gate for success metrics**
After the user proposes metrics, check: *"Is this Specific, Measurable, Achievable, Relevant, Time-bound? What tool will measure it?"*

**Fix 11: Add Edge Cases & Error States section to Phase 2 PRD template**

**Fix 12: Make HTML prototypes optional (unblock PRD from Phase 3)**
Move the Feature Funnel's acceptance criteria definition into Phase 2, not Phase 3. Make prototypes an offer: *"Want me to build an HTML mockup? (optional)"*

---

### 🟡 MINOR — Quality Improvements

**Fix 13: Add "kill the idea" path to Phase 1 Verdict**
If evidence shows the problem isn't real, the verdict should say: *"Not worth building in this form because [evidence]. Consider pivoting to: [alternative]."*

**Fix 14: Add non-functional requirements to Phase 4 Engineering Spec**
Add a section: Performance, Security, Accessibility targets with specific measurable thresholds.

**Fix 15: Add Fast Mode declaration at session start**
Let the user choose: *"Quick PRD (1-2 hrs) or Deep Mode (full research + prototypes + engineering spec)?"*

**Fix 16: Add source quality hierarchy to Global Research Protocol**
Rank: User complaints > Competitor pages > Industry reports > Academic > GitHub > Blogs

**Fix 17: Replace Fact-Checker/Alignment-Checker subagents with inline flags**
Use `[UNVERIFIED]` and `[SCOPE CREEP?]` inline markers instead of subagent ceremonies. Far more practical for solo founders.

**Fix 18: Add monitoring/observability task to AGENTS.md Phase 3**
*"Instrument success metrics (set up Posthog/Plausible/Mixpanel event tracking)"*

---

## PART 5: SUMMARY SCORECARD

| Dimension | Score | Grade | Key Finding |
|-----------|-------|-------|-------------|
| Problem Discovery (Phase 1) | 82/100 | B+ | Solid 5 Whys, but root cause needs hypothesis label |
| PRD Template Quality | 52/100 | D | Missing Non-Goals, Assumptions, Why Now, Edge Cases, Given-When-Then |
| Solution Validation (Phase 2) | 68/100 | C+ | 19 questions is too many; metrics lack SMART enforcement |
| Feature Funnel (Phase 3) | 65/100 | C+ | Prototypes gate the PRD — architectural error |
| Engineering Spec (Phase 4) | 76/100 | B | Missing NFRs; deployment section thin |
| AGENTS.md Build Plan (Phase 5) | 82/100 | B+ | Solid. Missing observability + rollback. |
| Research Protocol | 70/100 | B- | WebFetch missing; no source quality hierarchy |
| Complexity Calibration | 48/100 | D+ | Severely over-engineered for solo indie founders |
| System Compatibility | 20/100 | F | Directly contradicts AGENTS.md batch-question rule |
| Interview Methodology | 85/100 | A- | Correct. Just needs the override declaration. |
| **Overall** | **67/100** | **C+** | **Bones are excellent. PRD section and system conflicts need urgent fixes.** |

---

## Evidence Index

| # | Source | Used In |
|---|--------|---------|
| 1 | lennysnewsletter.com — 7-section 1-Pager template | Section 1.3, Fix 2 |
| 2 | atlassian.com — PRD requirements guide (full read) | Section 1.1, 1.2, 2.4 |
| 3 | prodmgmt.world — Non-goals, lean PRD | Section 1.2, 1.3, 2.7 |
| 4 | smartwareadvisors.com — Scope creep as PRD failure mode | Section 2.10 |
| 5 | qualitygurus.com — 5 Whys validation failure | Section 1.4, 2.5 Gap 1 |
| 6 | imd.org / infoq.com / flevy.com — 5 Whys limitations | Section 1.4 |
| 7 | sivoinsights.com / jtbd.info — JTBD + User Story | Section 1.5, Fix 8 |
| 8 | koji.so / theprfaq.com — Amazon PR/FAQ vs PRD | Section 1.6 |
| 9 | scrumalliance.org — Given-When-Then acceptance criteria | Section 2.6, Fix 9 |
| 10 | chatprd.ai / prodmgmt.world — AI PRD tool analysis | Section 1.7 |
| 11 | perforce.com — NFRs in PRD | Section 2.8, Fix 14 |
| 12 | medium.com — One-pager PRD; don't over-document | Section 2.6 Gap 2 |
| 13 | prd-studio.com — Edge cases reduce post-launch bugs | Section 2.6, Fix 11 |
| 14 | aakashg.com — Marty Cagan: PRDs that neuter engineers | Section 1.1 |
| 15 | productschool.com — PRD section standards | Section 1.2 |
