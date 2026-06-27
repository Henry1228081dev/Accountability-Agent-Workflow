# In-Depth Competitor Research: Human & Punitive Accountability

Following the `/vibe-psi` protocol, I have scoured Reddit (r/ADHD, r/productivity) and user complaints to validate the failure modes of our two new competitor categories. 

Here is the deep-dive research to review before we add it to the main `research-AccountabilityAgent.md` file.

## 1. Evidence Ledger

| Claim | Source Type | What it says | Product Impact for Brutal Auditor |
|-------|-------------|--------------|-----------------------------------|
| **Focusmate partners often ghost, causing the system to break.** | Reddit (r/ADHD) | Users frequently complain about partner flakiness, arriving late, or turning cameras off, which ruins the body-doubling effect. | **The Auditor must be 100% reliable.** Unlike humans, an AI agent is always available instantly, 24/7, with zero scheduling friction. |
| **Focusmate requires high-friction scheduling.** | Reddit (r/productivity) | Sessions must be booked in 25/50/75 min blocks. | **The Auditor must be reactive.** It must intervene the exact second you open Instagram, without needing a pre-booked calendar slot. |
| **Boss as a Service (BaaS) lacks acute intervention.** | Reddit/Review | BaaS checks in asynchronously via email/chat. It doesn't physically stop you from procrastinating in the moment. | **The Auditor must be synchronous.** Checking your to-do list at 5 PM does not stop a 2 PM doomscrolling loop. |
| **Alarmy is bypassed in a "hot state" by deleting the app.** | Reddit (r/getdisciplined) | Users subconsciously force-restart their phones, delete the app, or spam the math puzzle screen while sleep-deprived to bypass the alarm. | **The Auditor must be un-bypassable.** Standard app UI is too weak. We must use `SYSTEM_ALERT_WINDOW` overlays and Android Device Admin to prevent uninstalling. |
| **Pavlok is unreliable and context-blind.** | Reddit (r/ADHD) | While the physical shock works for waking up, the device struggles to integrate with screen-time natively. Users must manually trigger it or use complex IFTTT workflows. | **The Auditor must be context-aware.** It must natively detect the package name (e.g., `com.instagram.android`) and intervene automatically without relying on user-triggered hardware. |

## 2. Synthesized Addition for the Research Doc

If approved, this is the exact text we will append to Section 2 of `research-AccountabilityAgent.md`:

### D. Human Accountability Services (Boss as a Service, Focusmate)
* **Mechanics:** These rely on human social pressure. "Boss as a Service" forces users to submit daily proof to a human who follows up asynchronously. "Focusmate" uses synchronous "body doubling" where users join a video call with a stranger to work silently.
* **Failure Modes:**
  1. **High Friction & Scheduling:** Focusmate requires booking a slot ahead of time. When a dopamine capture loop hits unexpectedly, there is no time to schedule a session.
  2. **Human Flakiness (The Ghosting Loophole):** Reddit reviews for Focusmate highlight partner flakiness (ghosting or leaving cameras off) as a major failure point that ruins the accountability state.
  3. **Lack of Acute Intervention:** Boss as a Service operates asynchronously. If a user is doomscrolling at 2 PM, an email from their "Boss" at 5 PM does nothing to break the immediate cognitive capture. 

### E. Physical Punishment Hardware (Pavlok, Alarmy)
* **Mechanics:** Hardware wearables like Pavlok deliver a physical electric shock to the user for failing habits. Apps like Alarmy force the user to complete hardcore tasks (math problems, scanning barcodes) to silence an alarm.
* **Failure Modes:**
  1. **The "Hot State" Bypass:** As documented heavily by Alarmy users, when in a highly impulsive "hot state" (or sleep-deprived), users will subconsciously force-restart their phone or delete the app entirely rather than do the math puzzle. Standard app UI cannot withstand a desperate user.
  2. **Context Blindness:** Pavlok cannot natively "see" when the user enters a doomscrolling loop on their phone screen to deliver the punishment automatically. It relies on the user wearing the device and setting up complex third-party API triggers.

---

> [!IMPORTANT]  
> Does this evidence and synthesis align with your vision for the Brutal Auditor? If so, I will merge this directly into the main `research-AccountabilityAgent.md` file.
