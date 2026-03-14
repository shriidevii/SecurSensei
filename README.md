# SecurSensei: Enterprise DevSecOps Platform

![Theme](https://img.shields.io/badge/Theme-Agentic_AI-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.9+-yellow?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?style=for-the-badge)
![Gemini](https://img.shields.io/badge/AI_Engine-Gemini_2.5_Flash-8E75B2?style=for-the-badge)

**An autonomous, multi-agent AI swarm that identifies, classifies, and self-heals code vulnerabilities in real-time.** *Built for the Hack & Break: Generative AI & Cybersecurity Innovation Challenge 2026 (IIT Bombay).*

---

## The Problem: SAST Alert Fatigue
Traditional Static Application Security Testing (SAST) tools generate overwhelming lists of false positives and vulnerabilities. They operate on a "detect-only" paradigm, shifting the entire burden of remediation onto developers. This causes severe workflow disruption, context-switching, and delayed secure deployments.

## The Solution: Agentic Self-Healing Code
SecurSensei transitions application security from "detect-only" to "detect-and-remediate." It utilizes an **Agentic AI Swarm Architecture** with a cyclical ReAct (Reasoning and Acting) loop to autonomously audit, classify (MITRE CWE), and patch source code without human intervention.

### The Multi-Agent Workflow
Instead of a single, linear LLM prompt, SecurSensei orchestrates three specialized agents:
1. ** Auditor Agent:** Scans the Abstract Syntax Tree (AST) to identify OWASP vulnerabilities and map them to MITRE CWE classifications.
2. ** Remediation Agent:** Ingests the threat intelligence and the original code to engineer a parameterized, secure code patch.
3. ** Verification Agent (The Critic):** Acts as an autonomous LLM-as-a-Judge. It evaluates the proposed patch for syntax errors and regression. If the patch fails, it forces the Remediation Agent into a self-correcting loop until a verifiable secure patch is generated.

## Key Features
* **Cyclical Reasoning (ReAct Loop):** Built-in self-correction prevents AI hallucinations and guarantees secure code output.
* **Enterprise UI/UX:** A clean, SaaS-style dashboard featuring executive metrics, threat intelligence data, and side-by-side "Git Diff" style code comparisons.
* **Exportable Compliance:** Automatically generates downloadable `.md` security audit reports for compliance tracking.

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/SecurSensei.git](https://github.com/YOUR_USERNAME/SecurSensei.git)
   cd SecurSensei