# Accountability Agent (The Brutal Auditor) - Project Context

*This document serves as the compressed memory and master context for the Accountability Agent R&D project. It contains all previously discussed solutions, psychological frameworks, and technical mechanisms.*

## 1. The Core Problem
Standard productivity tools (blockers, Screen Time, Beeminder) fail because they treat distraction as a logical error rather than an emotional one. When caught in a dopamine loop, the brain's executive function (Prefrontal Cortex) is overridden by the emotional center (Amygdala). 
* **The Fatal Flaw of Current Systems:** Lying is too easy. If a system relies on manual reporting or texting a human friend for accountability, the user will "weasel" out of it when they are desperate for dopamine.
* **The Goal:** Build an R&D framework for an inescapable, "Zero-Trust" accountability agent that instills **FEAR of failure** by making the user feel constantly watched and ruthlessly judged.

## 2. The Persona: The Aesthetic Paradox (The Valley Girl / Disappointed Father)
The AI Auditor does not sound like a generic robot. It uses a specific psychological contrast to break the user's defenses. It sounds like a Valley Girl, but talks to you like a bitterly disappointed father:
* **The Voice (The "Vocal Smile"):** Extremely cheerful, sunny, enthusiastic "Valley Girl" aesthetic.
* **The Content (The "Disappointed Father"):** Brutally cold, surgical, and humiliating facts. It attacks the user's ego directly, pointing out the exact consequences of their procrastination (e.g., "Same room. Same desk. Zero money."). It uses their own quotes against them to highlight their hypocrisy, delivering a disappointed, sarcastic lecture with a smile.

## 2.5 The Interaction Loop
* **Onboarding:** A long back-and-forth where the model interrogates the user to understand their strengths, weaknesses, and goals, compiling this into a persistent `user.md` file.
* **Daily/Weekly Goals:** The user inputs their weekly goals and daily tasks every morning.
* **The Nudge (Texting/Calling):** The model grabs the schedule and texts them during working sessions. Example: *"Are you already in the trenches, or are you still cuddling with the version of yourself that settles for 'almost'?"*
* **The Escalation:** If the user ignores the texts or fails the audit, the agent will **call the phone** to step on them, yell at them, and force them back to work.

## 3. The Phone Strategy: The "Fear & Surveillance" Illusion (CURRENT FOCUS)
Instead of relying on human checks, the mobile app creates intense paranoia. The goal is to make the user feel like every move is recorded, so if they mess up, they know they are "cooked."
* **The Screen Recording Threat (`MediaProjection` API):** We activate Android's screen recording API. Even if we don't save the video, Android forces a highly visible "Screencasting" warning and status bar icon. The user *feels* watched.
* **The Green Camera Dot:** By silently pinging the front-facing camera, modern Android versions display a bright green privacy dot, creating the chilling sensation that the phone is "looking" at them.
* **The Pulsing Red Overlay (`SYSTEM_ALERT_WINDOW`):** Drawing a persistent red "recording" border or dot over the screen to mimic professional surveillance.
* **Random Audio Audits:** Unpredictable Text-to-Speech (TTS) voices breaking the silence: *"Session recorded. 14 minutes remaining. Do not switch tabs."*
* **Zero-Latency Blocking:** Using Android's `AccessibilityService` to instantly detect when a distracting app is opened and throw up a black unbypassable overlay before they see a single dopamine-inducing post.

## 4. The Desktop Strategy: Zero-Trust Proof-of-Work (PAUSED)
To solve the "lying is too easy" problem for actual work tasks, the desktop environment must rely on automated evidence, not self-reporting.
* **API Truth Layer:** Using Google Docs/Workspace APIs to check timestamps, word count diffs, and exact edit histories to prove the user actually typed.
* **LLM Fact-Checking:** Passing submitted links or snippets to a cheap LLM to verify the content matches the pledged task (preventing gibberish submission).
* **Context Monitoring:** A desktop daemon that monitors active window titles and processes to catch if the user is sitting on a "YouTube" tab during deep work hours.

## 5. Current R&D Status
We are currently focusing **100% on the Android Phone implementation**, specifically researching the exact code and API requirements to trigger the "Illusion of Surveillance" (Screen Recording warnings, Camera Dots, and Overlays).
