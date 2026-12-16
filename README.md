The FraudShield prototype is a client-side React web application designed as a pre-payment security companion and awareness trainer. Rather than requiring direct integration into restricted banking APIs, it intercepts fraud right before a user enters their UPI PIN and trains them to recognize social engineering.



1. Core Functional Modules
Pre-Pay UPI & QR Risk Scanner:

Heuristic Scoring Engine: Evaluates a payee's Virtual Payment Address (VPA), transaction amount, and intent (Pay vs. Collect) against a local threat ledger and syntactic rules—flagging unverified handles (@ybl, @axl), urgency keywords (kyc, refund, prize, helpdesk), and incoming collect requests.

Multilingual Voice Alerts: Uses the browser's Web Speech API (speechSynthesis) to read out high-risk warnings in either English or Hindi, protecting non-tech-savvy users and senior citizens who might ignore small warning banners.

Senior Guardian Co-Sign: Automatically locks the payment workflow when a transaction exceeds ₹5,000 or scores above 60/100, requiring a simulated trusted contact ("Guardian") approval before proceeding.

SMS & Link Phishing Detector:

Token-Level Trigger Highlighting: Scans pasted SMS or WhatsApp messages for social-engineering urgency cues (e.g., electricity disconnection, digital arrest, APK download), suspicious URL shorteners, and fake domain extensions, highlighting the exact red-flag phrases inline.

Scam Sandbox Dojo:

Interactive Muscle-Memory Training: Presents realistic smartphone scenarios (OLX QR scams, cashback collect requests, remote-access screen-sharing calls, and fake wrong-transfer refund texts). Users decide whether to trust or reject each prompt, building a live Cyber Immunity Score.

Closed-Loop 1930 Cyber SOS:

Instant Evidence Packet: Auto-formats incident details (UTR number, scammer VPA, amount, timestamp) into a structured complaint ready for India's 1930 Cybercrime Helpline and bank nodal officers.

Live Threat Ledger Update: Submitting a report immediately appends the scammer's VPA into the app's active threat state—meaning scanning that same VPA in Tab 1 right afterward triggers an instant Critical Community Threat block



2. Technical Architecture & Hackathon AlignmentLayerPrototype ImplementationProduction / Round 2 Scale-UpFrontend UISingle-file React (useState, useMemo) with Tailwind-style utility classesProgressive Web App (PWA) with html5-qrcode live camera scanningRisk EngineDeterministic rule weights + regex pattern matching + dynamic state ledgerFastAPI backend running XGBoost (VPA/metadata) + DistilBERT (SMS NLP) under 200msAccessibilityNative browser Web Speech API (en-IN & hi-IN locales)Multi-regional TTS support (Bhojpuri, Maithili, Bengali, Tamil)Data Privacy100% synthetic presets and local browser memory (zero real PII/financial data)Anonymized SHA-256 hashed VPA threat intelligence sharing
