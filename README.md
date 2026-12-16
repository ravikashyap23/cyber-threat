# cyber-threat
catching frauds
import React, { useState, useEffect, useMemo } from 'react';
import {
  Shield,
  ShieldAlert,
  ShieldCheck,
  ShieldOff,
  QrCode,
  MessageSquareWarning,
  GraduationCap,
  Siren,
  Volume2,
  VolumeX,
  AlertTriangle,
  CheckCircle2,
  XCircle,
  Sparkles,
  UserCheck,
  Lock,
  Copy,
  Check,
  Download,
  RefreshCw,
  ArrowRight,
  Info,
  Award,
  PhoneCall,
  Globe,
  ScanLine,
  Eye,
  Flag,
  Layers,
  ChevronRight,
  Terminal
} from 'lucide-react';

// ============================================================================
// SYNTHETIC DATASETS & SCAM KNOWLEDGE BASE (100% Dummy / Hackathon Safe)
// ============================================================================

const INITIAL_COMMUNITY_THREATS = [
  {
    vpa: 'rbi.kyc.refund@ybl',
    reports: 48,
    category: 'Fake KYC / Collect Trap',
    lastReported: '12 mins ago'
  },
  {
    vpa: 'support-paytm99@axl',
    reports: 31,
    category: 'Spoofed Customer Care',
    lastReported: '34 mins ago'
  },
  {
    vpa: 'win.lottery77@ibl',
    reports: 92,
    category: 'High-Risk Mule Account',
    lastReported: '1 hr ago'
  },
  {
    vpa: 'olx.army.buyer@okaxis',
    reports: 64,
    category: 'Marketplace QR Scam',
    lastReported: '2 hrs ago'
  }
];

const UPI_PRESETS = [
  {
    id: 'safe-merchant',
    label: 'Safe Local Merchant',
    tag: 'SAFE',
    vpa: 'tea.stall@okicici',
    amount: 45,
    isCollect: false,
    qrPayload: 'upi://pay?pa=tea.stall@okicici&pn=Sharma%20Tea%20Stall&am=45&cu=INR'
  },
  {
    id: 'kyc-trap',
    label: 'Fake KYC Collect Trap',
    tag: 'DANGER',
    vpa: 'rbi.kyc.refund@ybl',
    amount: 4999,
    isCollect: true,
    qrPayload: 'upi://collect?pa=rbi.kyc.refund@ybl&pn=RBI%20KYC%20Refund%20Desk&am=4999&cu=INR'
  },
  {
    id: 'spoof-care',
    label: 'Spoofed Customer Care',
    tag: 'DANGER',
    vpa: 'support-paytm99@axl',
    amount: 8500,
    isCollect: true,
    qrPayload: 'upi://collect?pa=support-paytm99@axl&pn=Paytm%20Helpdesk%20Official&am=8500&cu=INR'
  },
  {
    id: 'mule-account',
    label: 'High-Risk Mule Account',
    tag: 'DANGER',
    vpa: 'win.lottery77@ibl',
    amount: 12000,
    isCollect: false,
    qrPayload: 'upi://pay?pa=win.lottery77@ibl&pn=Mega%20Prize%20Claim&am=12000&cu=INR'
  }
];

const SMS_SAMPLES = [
  {
    id: 'electricity',
    label: 'Fake Electricity Disconnect SMS',
    badge: 'High Risk',
    text: 'URGENT: Dear Consumer, your Electricity power will be disconnected tonight at 9:30 PM because your previous month bill update failed. Call Electricity Officer immediately at +91-9876500112 or download QuickUpdate.apk at http://bit.ly/ebill-kyc-now'
  },
  {
    id: 'courier',
    label: 'Fake Courier / Customs Link',
    badge: 'High Risk',
    text: 'IndiaPost Alert: Your parcel IN8849201 is held at customs due to incomplete address & unpaid duty of Rs.49. Update KYC & pay within 2 hours to avoid return: https://indiapost-track-verify.xyz/pay'
  },
  {
    id: 'digital-arrest',
    label: 'Digital Arrest / Police Scam',
    badge: 'Critical',
    text: 'CBI CYBER CELL NOTICE: An illegal parcel with 5 passports & narcotics is linked to your Aadhaar. You are under Digital Arrest. Join Skype verification immediately or warrant will be issued. Transfer security deposit to clear FIR.'
  },
  {
    id: 'genuine-bank',
    label: 'Genuine Bank Debit Alert',
    badge: 'Safe',
    text: 'HDFC Bank: Rs 450.00 debited from a/c **4821 on 16-12-26 to VPA metro.card@okhdfcbank (UPI Ref No 635198234112). Not you? Call 18002586161.'
  }
];

const DOJO_SCENARIOS = [
  {
    id: 'olx-qr',
    title: 'Scenario 1: OLX Buyer QR Code Trap',
    difficulty: 'Beginner',
    channel: 'WhatsApp Chat + UPI QR',
    sender: '+91 98210-XXXXX (Army Officer Profile Pic)',
    message:
      '"I am buying your study table for ₹6,000. Since I am posted at border, I am sending you a QR code. Scan it and enter your UPI PIN so the ₹6,000 gets credited to your bank account immediately!"',
    payloadPreview: 'upi://pay?pa=army.buyer88@ybl&am=6000 (DEBIT REQUEST)',
    options: [
      {
        id: 'pin',
        text: 'Scan QR & enter UPI PIN to receive ₹6,000',
        isCorrect: false,
        feedback:
          'TRAP TRIGGERED! You NEVER need to scan a QR code or enter your UPI PIN to RECEIVE money. Entering your PIN authorizes money leaving your account.'
      },
      {
        id: 'decline',
        text: 'Refuse QR scan, share only VPA/number & block if pressured',
        isCorrect: true,
        feedback:
          'SPOT ON! Receiving money on UPI requires zero PIN entry and zero QR scanning. Scammers use fake authority profiles (like Army/Police) to build false trust.'
      },
      {
        id: 'test-1rs',
        text: 'Send ₹1 first to verify the buyer’s QR code',
        isCorrect: false,
        feedback:
          'RISKY! Sending ₹1 reveals your active VPA and encourages the scammer to push a larger collect request while keeping you engaged.'
      }
    ],
    psychology: 'Authority Bias + Technical Misconception (confusing Pay vs. Receive flows).'
  },
  {
    id: 'cashback-card',
    title: 'Scenario 2: Fake Cashback Scratch Card',
    difficulty: 'Intermediate',
    channel: 'In-App Collect Notification',
    sender: 'Official-Cashback-Rewards@axl',
    message:
      'Congratulations! You won ₹1,499 GooglePay Diwali Cashback! Tap "PAY / ACCEPT" and enter UPI PIN to claim reward before it expires in 01:59 mins.',
    payloadPreview: 'COLLECT REQUEST: ₹1,499.00 → Official-Cashback-Rewards@axl',
    options: [
      {
        id: 'claim',
        text: 'Tap Pay & enter PIN before the 2-minute timer ends',
        isCorrect: false,
        feedback:
          'SCAMMED! Scammers disguise "Collect Money" requests with names like "Cashback-Rewards". Tapping Pay deducts ₹1,499 from your account.'
      },
      {
        id: 'decline-report',
        text: 'Decline the Collect Request & mark VPA as Spam',
        isCorrect: true,
        feedback:
          'EXCELLENT! Legitimate cashback is credited automatically without any Collect Request or PIN authorization. Artificial countdown timers are a classic urgency trigger.'
      },
      {
        id: 'forward',
        text: 'Forward the link to friends so they can claim too',
        isCorrect: false,
        feedback:
          'UNSAFE! Forwarding malicious payment handles spreads the scam to your trusted contacts.'
      }
    ],
    psychology: 'Greed / Reward Bait + Scarcity Countdown Timer.'
  },
  {
    id: 'anydesk-kyc',
    title: 'Scenario 3: Screen-Sharing KYC Support Call',
    difficulty: 'Advanced',
    channel: 'Voice Call + SMS Link',
    sender: 'Bank-KYC-Desk (+91 70041-XXXXX)',
    message:
      '"Sir, your bank account will be blocked in 30 minutes due to expired PAN KYC. Download AnyDesk / RustDesk from our SMS link and read the 9-digit code so our server can auto-verify your UPI."',
    payloadPreview: 'SMS Link: http://kyc-update-support.in/RemoteHelp.apk',
    options: [
      {
        id: 'install',
        text: 'Install the remote support app & share the 9-digit code',
        isCorrect: false,
        feedback:
          'CRITICAL BREACH! Sharing a remote screen-sharing code lets attackers view your OTPs, banking apps, and drain your account silently.'
      },
      {
        id: 'hangup',
        text: 'Hang up immediately & verify KYC only inside the official bank app',
        isCorrect: true,
        feedback:
          'PERFECT DEFENSE! Banks NEVER ask customers to install screen-sharing apps (AnyDesk, TeamViewer, RustDesk) or download APKs via SMS.'
      },
      {
        id: 'share-pan',
        text: 'Read out your PAN & debit card CVV over the call instead',
        isCorrect: false,
        feedback:
          'NEVER! Sharing CVV, OTP, or card details over phone calls directly enables unauthorized card-not-present transactions.'
      }
    ],
    psychology: 'Fear of Account Suspension + Remote Access Takeover.'
  },
  {
    id: 'wrong-transfer',
    title: 'Scenario 4: "Wrong UPI Transfer" Refund Scam',
    difficulty: 'Intermediate',
    channel: 'Fake SMS + Phone Call',
    sender: '+91 81029-XXXXX',
    message:
      'You receive a normal personal SMS (not from your bank) saying "Rs 10,000 credited to your A/c". Seconds later, a caller cries: "Bhaiya, I accidentally sent ₹10,000 for my mother’s hospital bill to your UPI! Please refund ₹9,500 back right now!"',
    payloadPreview: 'SMS Sender: +91-81029-XXXXX (Personal Mobile Number, NOT Bank Header)',
    options: [
      {
        id: 'refund-now',
        text: 'Immediately transfer ₹9,500 out of empathy',
        isCorrect: false,
        feedback:
          'YOU LOST ₹9,500! Look at the SMS sender: it came from a 10-digit mobile number, not your bank. No money was ever credited to your account!'
      },
      {
        id: 'check-statement',
        text: 'Open your official Bank/UPI app to verify actual balance history first',
        isCorrect: true,
        feedback:
          'SMART MOVE! Always verify inside your actual bank passbook/UPI transaction history—never trust incoming SMS text alone. Even if real money arrives by mistake, ask them to raise a bank reversal.'
      },
      {
        id: 'send-half',
        text: 'Send ₹5,000 now and promise the rest tomorrow',
        isCorrect: false,
        feedback:
          'TRAP! Sending any money before checking your official bank statement falls right into the spoofed-SMS empathy scam.'
      }
    ],
    psychology: 'Empathy / Guilt Manipulation + Spoofed SMS Header.'
  }
];

// ============================================================================
// HEURISTIC + SIMULATED ML RISK SCORING ENGINE
// ============================================================================

function analyzeUpiTransaction({ vpa, amount, isCollect, communityThreats }) {
  const cleanVpa = (vpa || '').trim().toLowerCase();
  const numAmount = Number(amount) || 0;

  if (!cleanVpa) {
    return {
      score: 0,
      level: 'IDLE',
      reasons: [],
      vpaHandle: '',
      pspProvider: ''
    };
  }

  let score = 8; // Base minimal network noise
  const reasons = [];

  const parts = cleanVpa.split('@');
  const handle = parts[0] || '';
  const psp = parts[1] || '';

  // 1. Format & PSP validation
  const knownPsps = [
    'okicici',
    'okhdfcbank',
    'oksbi',
    'okaxis',
    'ybl',
    'ibl',
    'axl',
    'paytm',
    'upi',
    'apl',
    'ikwik'
  ];

  if (parts.length !== 2 || !handle || !psp) {
    score += 35;
    reasons.push({
      severity: 'high',
      title: 'Malformed VPA / Unverified Identifier',
      detail: 'Input does not match standard username@bankhandle UPI structure.'
    });
  } else if (!knownPsps.includes(psp)) {
    score += 22;
    reasons.push({
      severity: 'medium',
      title: `Uncommon PSP Handle (@${psp})`,
      detail: 'Handle is outside primary NPCI Tier-1 PSPs; verify merchant identity.'
    });
  }

  // 2. Community Threat Graph Hit
  const threatHit = communityThreats.find((t) => t.vpa.toLowerCase() === cleanVpa);
  if (threatHit) {
    score += 55;
    reasons.push({
      severity: 'critical',
      title: `Community Threat Ledger Hit (${threatHit.reports} Reports)`,
      detail: `Flagged for "${threatHit.category}" (Last reported ${threatHit.lastReported}).`
    });
  }

  // 3. Suspicious Impersonation & Bait Keywords
  const scamKeywords = [
    'kyc',
    'refund',
    'rbi',
    'support',
    'helpdesk',
    'care',
    'lottery',
    'prize',
    'win',
    'cashback',
    'reward',
    'army',
    'customs',
    'police',
    'cbi',
    'block',
    'verify'
  ];
  const matchedKeywords = scamKeywords.filter((kw) => handle.includes(kw));
  if (matchedKeywords.length > 0) {
    const kwPenalty = Math.min(45, matchedKeywords.length * 22);
    score += kwPenalty;
    reasons.push({
      severity: 'critical',
      title: `Brand / Authority Impersonation Tokens (${matchedKeywords.join(', ')})`,
      detail:
        'Legitimate banks, RBI, and official customer support never use personal or keyword-stuffed VPAs for refunds.'
    });
  }

  // 4. Collect Request Trap Analysis
  if (isCollect) {
    score += 28;
    reasons.push({
      severity: 'high',
      title: 'Collect / Pull Request Active',
      detail:
        'Authorizing this request DEBITS your account. Never approve a Collect request to receive money or cashback.'
    });
  }

  // 5. High-Entropy Digits / Random Suffix Check
  const digitCount = (handle.match(/\d/g) || []).length;
  if (digitCount >= 2 && matchedKeywords.length > 0) {
    score += 14;
    reasons.push({
      severity: 'medium',
      title: 'High-Entropy Handle Suffix',
      detail: 'Numeric suffixes appended to official-sounding names indicate disposable mule VPAs.'
    });
  }

  // 6. High-Value Transfer Anomaly
  if (numAmount >= 5000) {
    score += 12;
    reasons.push({
      severity: 'medium',
      title: `High-Value Transfer Threshold (₹${numAmount.toLocaleString('en-IN')})`,
      detail: 'Exceeds ₹5,000 safe-limit; Senior Guardian Co-Sign protection recommended.'
    });
  }

  // If clean & safe
  if (reasons.length === 0) {
    reasons.push({
      severity: 'safe',
      title: 'Verified PSP & Clean Reputation Graph',
      detail: 'No impersonation tokens, collect traps, or community fraud reports found.'
    });
  }

  score = Math.min(99, Math.max(4, score));
  const level = score >= 65 ? 'DANGER' : score >= 35 ? 'WARNING' : 'SAFE';

  return {
    score,
    level,
    reasons,
    vpaHandle: handle,
    pspProvider: psp
  };
}

function analyzeSmsPhishing(text) {
  const input = (text || '').trim();
  if (!input) {
    return null;
  }

  let score = 5;
  const triggers = [];

  const rules = [
    {
      regex: /(urgent|immediately|tonight|within\s*\d+\s*(hour|hr|min)|expire|suspended|blocked|disconnected)/gi,
      weight: 22,
      label: 'Artificial Urgency / Fear Trigger',
      tip: 'Scammers create panic so you act before verifying.'
    },
    {
      regex: /(bit\.ly|tinyurl|\.xyz|\.top|\.tk|ebill|kyc-now|track-verify|update-support)/gi,
      weight: 30,
      label: 'Suspicious / Shortened Lookalike URL',
      tip: 'Official Indian utilities & banks use verified .gov.in or official bank domains.'
    },
    {
      regex: /(\.apk|anydesk|teamviewer|rustdesk|quicksupport)/gi,
      weight: 40,
      label: 'Malicious APK / Remote Screen-Share Alert',
      tip: 'NEVER install .apk files or remote-control apps from SMS links.'
    },
    {
      regex: /(digital arrest|cbi|narcotics|customs|warrant|fir|aadhaar.*illegal)/gi,
      weight: 38,
      label: 'Law Enforcement / Digital Arrest Extortion Pattern',
      tip: 'Indian police & CBI never conduct "Digital Arrests" or demand money over calls/Skype.'
    },
    {
      regex: /(call.*(\+91|9\d{9}|8\d{9}|7\d{9}))/gi,
      weight: 20,
      label: 'Unverified 10-Digit Personal Callback Number',
      tip: 'Customer care uses official 1800 toll-free numbers, never random mobile numbers.'
    }
  ];

  rules.forEach((rule) => {
    const matches = input.match(rule.regex);
    if (matches && matches.length > 0) {
      score += rule.weight;
      triggers.push({
        label: rule.label,
        matched: [...new Set(matches.map((m) => m.trim()))].join(', '),
        tip: rule.tip
      });
    }
  });

  // Check for legitimate bank alert patterns
  const isGenuinePattern =
    /(debited from a\/c \*\*\d+|upi ref no \d{12}|1800\d{6,7})/i.test(input) &&
    triggers.length === 0;

  if (isGenuinePattern) {
    score = 6;
  } else {
    score = Math.min(99, score);
  }

  const verdict = score >= 60 ? 'PHISHING' : score >= 30 ? 'SUSPICIOUS' : 'SAFE';

  return {
    score,
    verdict,
    triggers
  };
}

// ============================================================================
// MAIN APPLICATION COMPONENT
// ============================================================================

export default function App() {
  const [activeTab, setActiveTab] = useState('scanner');
  const [lang, setLang] = useState('en'); // 'en' | 'hi'
  const [isSpeaking, setIsSpeaking] = useState(false);

  // Shared Community Threat Ledger (Updated when user submits SOS report!)
  const [communityThreats, setCommunityThreats] = useState(INITIAL_COMMUNITY_THREATS);

  // --- TAB 1: UPI & QR SCANNER STATE ---
  const [vpaInput, setVpaInput] = useState('rbi.kyc.refund@ybl');
  const [amountInput, setAmountInput] = useState('4999');
  const [isCollectRequest, setIsCollectRequest] = useState(true);
  const [qrPayloadText, setQrPayloadText] = useState(
    'upi://collect?pa=rbi.kyc.refund@ybl&pn=RBI%20KYC%20Refund%20Desk&am=4999&cu=INR'
  );
  const [guardianStatus, setGuardianStatus] = useState('pending'); // 'pending' | 'approved' | 'blocked'
  const [showQrModal, setShowQrModal] = useState(false);

  // --- TAB 2: SMS & LINK DETECTOR STATE ---
  const [smsText, setSmsText] = useState(SMS_SAMPLES[0].text);

  // --- TAB 3: SCAM SANDBOX DOJO STATE ---
  const [scenarioIdx, setScenarioIdx] = useState(0);
  const [selectedAnswers, setSelectedAnswers] = useState({}); // { [scenarioId]: optionId }

  // --- TAB 4: 1930 CYBER SOS STATE ---
  const [sosForm, setSosForm] = useState({
    victimName: '',
    bankName: '',
    utrNumber: '',
    scammerVpa: '',
    amountLost: '',
    incidentType: 'Fake KYC / Collect Request Scam',
    incidentTime: 'Within last 30 minutes (Golden Hour)',
    addToCommunityLedger: true
  });
  const [generatedPacket, setGeneratedPacket] = useState('');
  const [copiedPacket, setCopiedPacket] = useState(false);
  const [ledgerSyncedBanner, setLedgerSyncedBanner] = useState(false);

  // Reset guardian decision whenever transaction inputs change
  useEffect(() => {
    setGuardianStatus('pending');
  }, [vpaInput, amountInput, isCollectRequest]);

  // Stop speech synthesis on unmount
  useEffect(() => {
    return () => {
      if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
        window.speechSynthesis.cancel();
      }
    };
  }, []);

  // Computed Risk Analysis for Tab 1
  const scanResult = useMemo(
    () =>
      analyzeUpiTransaction({
        vpa: vpaInput,
        amount: amountInput,
        isCollect: isCollectRequest,
        communityThreats
      }),
    [vpaInput, amountInput, isCollectRequest, communityThreats]
  );

  // Computed Phishing Analysis for Tab 2
  const smsResult = useMemo(() => analyzeSmsPhishing(smsText), [smsText]);

  // Computed Dojo Score for Tab 3
  const dojoStats = useMemo(() => {
    const answeredIds = Object.keys(selectedAnswers);
    let correct = 0;
    answeredIds.forEach((sId) => {
      const scen = DOJO_SCENARIOS.find((s) => s.id === sId);
      const opt = scen?.options.find((o) => o.id === selectedAnswers[sId]);
      if (opt?.isCorrect) correct += 1;
    });
    const immunityScore = Math.round((correct / DOJO_SCENARIOS.length) * 100);
    return {
      answeredCount: answeredIds.length,
      correctCount: correct,
      immunityScore
    };
  }, [selectedAnswers]);

  // Web Speech API Helper (English & Hindi)
  const speakAlert = (customMessage) => {
    if (typeof window === 'undefined' || !('speechSynthesis' in window)) {
      return;
    }
    window.speechSynthesis.cancel();

    let messageToSpeak = customMessage;
    if (!messageToSpeak) {
      if (lang === 'hi') {
        if (scanResult.level === 'DANGER') {
          messageToSpeak = `सावधान! यह यूपीआई आईडी ${vpaInput} अत्यधिक जोखिम भरी है। इसका रिस्क स्कोर ${scanResult.score} प्रतिशत है। पैसे प्राप्त करने के लिए कभी भी यूपीआई पिन न डालें।`;
        } else if (scanResult.level === 'WARNING') {
          messageToSpeak = `चेतावनी! इस भुगतान में संदिग्ध संकेत मिले हैं। कृपया आगे बढ़ने से पहले प्राप्तकर्ता की जांच करें।`;
        } else {
          messageToSpeak = `यह यूपीआई आईडी सुरक्षित प्रतीत होती है। फिर भी पिन डालने से पहले नाम की पुष्टि करें।`;
        }
      } else {
        if (scanResult.level === 'DANGER') {
          messageToSpeak = `Danger Alert! High scam risk detected for ${vpaInput} with a risk score of ${scanResult.score} out of 100. Never enter your UPI PIN to receive money. Transaction blocked by FraudShield.`;
        } else if (scanResult.level === 'WARNING') {
          messageToSpeak = `Caution! Moderate risk indicators found for ${vpaInput}. Verify the recipient carefully before authorizing.`;
        } else {
          messageToSpeak = `Verified safe. ${vpaInput} shows no known scam patterns. Always confirm the recipient name before entering your PIN.`;
        }
      }
    }

    const utterance = new SpeechSynthesisUtterance(messageToSpeak);
    utterance.lang = lang === 'hi' ? 'hi-IN' : 'en-IN';
    utterance.rate = 0.96;
    utterance.onstart = () => setIsSpeaking(true);
    utterance.onend = () => setIsSpeaking(false);
    utterance.onerror = () => setIsSpeaking(false);

    window.speechSynthesis.speak(utterance);
  };

  const stopSpeaking = () => {
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      window.speechSynthesis.cancel();
      setIsSpeaking(false);
    }
  };

  // Load Preset in Tab 1
  const applyPreset = (preset) => {
    setVpaInput(preset.vpa);
    setAmountInput(String(preset.amount));
    setIsCollectRequest(preset.isCollect);
    setQrPayloadText(preset.qrPayload);
  };

  // Parse raw QR URI string
  const handleParseQrPayload = (rawUri) => {
    setQrPayloadText(rawUri);
    try {
      const isCollect = rawUri.toLowerCase().startsWith('upi://collect');
      const queryPart = rawUri.split('?')[1] || '';
      const params = new URLSearchParams(queryPart);
      const pa = params.get('pa');
      const am = params.get('am');
      if (pa) setVpaInput(pa);
      if (am) setAmountInput(am);
      setIsCollectRequest(isCollect);
      setShowQrModal(false);
    } catch (e) {
      // Fallback if user types plain VPA
      setVpaInput(rawUri.trim());
      setShowQrModal(false);
    }
  };

  // Fill Sample Incident in Tab 4
  const fillSampleSos = () => {
    setSosForm({
      victimName: 'Aarav Sharma (Synthetic Demo User)',
      bankName: 'State Bank of India (SBI)',
      utrNumber: '635190482711',
      scammerVpa: 'fast.refund.kyc@ybl',
      amountLost: '14500',
      incidentType: 'Fake KYC / Collect Request Scam',
      incidentTime: '15 minutes ago (Golden Hour Active)',
      addToCommunityLedger: true
    });
  };

  // Generate 1930 Evidence Packet & Optionally Sync to Live Threat Ledger
  const handleGenerateSosPacket = (e) => {
    e.preventDefault();
    const vpaClean = (sosForm.scammerVpa || 'unknown.scammer@upi').trim().toLowerCase();
    const amt = sosForm.amountLost || '0';
    const utr = sosForm.utrNumber || 'PENDING-UTR';
    const timestamp = new Date().toLocaleString('en-IN', { timeZone: 'Asia/Kolkata' });

    const packet = `====================================================================
NATIONAL CYBERCRIME REPORTING PORTAL (1930) & BANK NODAL ESCALATION
Generated via FraudShield Emergency SOS Engine | ${timestamp} IST
====================================================================

1. PRIORITY CLASSIFICATION:
   - Status: GOLDEN HOUR FUND-FREEZE REQUEST (RBI 2026 Zero/Limited Liability)
   - Incident Category: ${sosForm.incidentType}
   - Time Elapsed: ${sosForm.incidentTime}

2. VICTIM & TRANSACTION DETAILS (SYNTHETIC DEMO RECORD):
   - Complainant Name: ${sosForm.victimName || 'Citizen Complainant'}
   - Remitting Bank: ${sosForm.bankName || 'Primary UPI Bank'}
   - UPI Transaction Ref / UTR No.: ${utr}
   - Disputed Amount: INR ${Number(amt).toLocaleString('en-IN')}.00

3. SUSPECT / BENEFICIARY IDENTIFIERS:
   - Fraudulent UPI ID (VPA): ${vpaClean}
   - Action Requested: Immediate Lien Marking & Debit Freeze on Beneficiary Account

4. DECLARATION & STATUTORY REQUEST:
   I hereby report an unauthorized/fraudulent digital payment transaction
   referenced by UTR ${utr}. Kindly freeze the disputed funds at the
   beneficiary PSP/Bank level immediately under I4C Citizen Financial Cyber
   Frauds Reporting and Management System (CFCFRMS) protocols.
====================================================================`;

    setGeneratedPacket(packet);

    if (sosForm.addToCommunityLedger && vpaClean.includes('@')) {
      setCommunityThreats((prev) => {
        const exists = prev.some((item) => item.vpa.toLowerCase() === vpaClean);
        if (exists) {
          return prev.map((item) =>
            item.vpa.toLowerCase() === vpaClean
              ? { ...item, reports: item.reports + 1, lastReported: 'Just now' }
              : item
          );
        }
        return [
          {
            vpa: vpaClean,
            reports: 1,
            category: sosForm.incidentType,
            lastReported: 'Just now (SOS Synced)'
          },
          ...prev
        ];
      });
      setLedgerSyncedBanner(true);
    }
  };

  const handleCopyPacket = () => {
    if (!generatedPacket) return;
    navigator.clipboard.writeText(generatedPacket);
    setCopiedPacket(true);
    setTimeout(() => setCopiedPacket(false), 2500);
  };

  const handleDownloadPacket = () => {
    if (!generatedPacket) return;
    const blob = new Blob([generatedPacket], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `FraudShield_1930_Evidence_${sosForm.utrNumber || 'Report'}.txt`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const needsGuardianCoSign = Number(amountInput) > 5000 || scanResult.score > 60;

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 font-sans selection:bg-emerald-500/30 selection:text-emerald-200">
      {/* =====================================================================
          TOP NAVIGATION & TRUST HEADER
      ===================================================================== */}
      <header className="sticky top-0 z-40 border-b border-slate-800/90 bg-slate-950/90 backdrop-blur-md">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3.5 flex flex-wrap items-center justify-between gap-3">
          {/* Brand Identity */}
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-700 flex items-center justify-center shadow-lg shadow-emerald-950/60 border border-emerald-400/30">
              <Shield className="w-5 h-5 text-white" />
            </div>
            <div>
              <div className="flex items-center gap-2">
                <h1 className="text-lg sm:text-xl font-bold tracking-tight text-white">
                  FraudShield
                </h1>
                <span className="hidden sm:inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-amber-500/15 text-amber-300 border border-amber-500/30">
                  <Sparkles className="w-3 h-3" />
                  Synthetic Sandbox Data | Hackathon Prototype
                </span>
              </div>
              <p className="text-xs text-slate-400">
                Real-Time UPI Scam Defense &amp; Citizen Cyber Awareness
              </p>
            </div>
          </div>

          {/* Right Controls: Language Toggle & Threat Counter */}
          <div className="flex items-center gap-2.5">
            <div className="hidden md:flex items-center gap-2 px-3 py-1.5 rounded-lg bg-slate-900 border border-slate-800 text-xs text-slate-300">
              <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
              <span>Threat Graph:</span>
              <strong className="text-white">{communityThreats.length} Active Mule VPAs</strong>
            </div>

            {/* English / Hindi Voice & Alert Toggle */}
            <div
              className="inline-flex rounded-lg bg-slate-900 p-1 border border-slate-800"
              role="group"
              aria-label="Language Selector"
            >
              <button
                type="button"
                onClick={() => setLang('en')}
                className={`px-2.5 py-1 rounded-md text-xs font-semibold transition ${
                  lang === 'en'
                    ? 'bg-emerald-600 text-white shadow-sm'
                    : 'text-slate-400 hover:text-white'
                }`}
              >
                EN
              </button>
              <button
                type="button"
                onClick={() => setLang('hi')}
                className={`px-2.5 py-1 rounded-md text-xs font-semibold transition ${
                  lang === 'hi'
                    ? 'bg-emerald-600 text-white shadow-sm'
                    : 'text-slate-400 hover:text-white'
                }`}
              >
                हिंदी
              </button>
            </div>
          </div>
        </div>

        {/* Mobile Sandbox Pill */}
        <div className="sm:hidden px-4 pb-2">
          <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-amber-500/15 text-amber-300 border border-amber-500/30">
            <Sparkles className="w-3 h-3" />
            Synthetic Sandbox Data | Hackathon Prototype
          </span>
        </div>

        {/* 4-Module Interactive Navigation Bar */}
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 border-t border-slate-900">
          <nav className="flex overflow-x-auto no-scrollbar gap-1.5 py-2" aria-label="Modules">
            {[
              {
                id: 'scanner',
                label: lang === 'hi' ? '1. UPI और QR स्कैनर' : '1. Pre-Pay UPI & QR Scanner',
                icon: ScanLine,
                badge: scanResult.level === 'DANGER' ? 'ALERT' : null
              },
              {
                id: 'sms',
                label: lang === 'hi' ? '2. SMS / लिंक डिटेक्टर' : '2. SMS & Link Phishing Detector',
                icon: MessageSquareWarning,
                badge: null
              },
              {
                id: 'dojo',
                label: lang === 'hi' ? '3. स्कैम सैंडबॉक्स डोजो' : '3. Scam Sandbox Dojo',
                icon: GraduationCap,
                badge: `${dojoStats.immunityScore}%`
              },
              {
                id: 'sos',
                label: lang === 'hi' ? '4. 1930 साइबर SOS' : '4. 1-Tap 1930 Cyber SOS',
                icon: Siren,
                badge: 'SOS'
              }
            ].map((tab) => {
              const Icon = tab.icon;
              const isActive = activeTab === tab.id;
              return (
                <button
                  key={tab.id}
                  type="button"
                  onClick={() => setActiveTab(tab.id)}
                  className={`flex items-center gap-2 px-3.5 py-2.5 rounded-xl text-xs sm:text-sm font-semibold whitespace-nowrap transition-all ${
                    isActive
                      ? 'bg-slate-800 text-white border border-slate-700 shadow-sm'
                      : 'text-slate-400 hover:text-slate-200 hover:bg-slate-900/70'
                  }`}
                >
                  <Icon
                    className={`w-4 h-4 ${
                      isActive
                        ? tab.id === 'sos'
                          ? 'text-rose-400'
                          : 'text-emerald-400'
                        : 'text-slate-500'
                    }`}
                  />
                  <span>{tab.label}</span>
                  {tab.badge && (
                    <span
                      className={`px-1.5 py-0.5 text-[10px] rounded-md font-bold ${
                        tab.badge === 'ALERT' || tab.badge === 'SOS'
                          ? 'bg-rose-500/20 text-rose-300 border border-rose-500/30'
                          : 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/30'
                      }`}
                    >
                      {tab.badge}
                    </span>
                  )}
                </button>
              );
            })}
          </nav>
        </div>
      </header>

      {/* =====================================================================
          MAIN WORKSPACE CONTAINER
      ===================================================================== */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 sm:py-8">
        {/* -------------------------------------------------------------------
            MODULE 1: PRE-PAY UPI & QR RISK SCANNER
        ------------------------------------------------------------------- */}
        {activeTab === 'scanner' && (
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
            {/* LEFT COLUMN: INPUT & PRESETS (7 cols) */}
            <div className="lg:col-span-7 space-y-6">
              <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-5 sm:p-6 shadow-xl">
                <div className="flex flex-wrap items-center justify-between gap-2 mb-4">
                  <div>
                    <h2 className="text-lg sm:text-xl font-bold text-white flex items-center gap-2">
                      <ShieldCheck className="w-5 h-5 text-emerald-400" />
                      {lang === 'hi'
                        ? 'भुगतान से पहले UPI और QR जोखिम जांच'
                        : 'Pre-Transaction UPI & QR Risk Analyzer'}
                    </h2>
                    <p className="text-xs sm:text-sm text-slate-400 mt-0.5">
                      {lang === 'hi'
                        ? 'पिन डालने से पहले किसी भी UPI ID या QR कोड की सुरक्षा जांचें।'
                        : 'Inspect VPA entropy, collect-request traps, and community threat graph hits before entering your PIN.'}
                    </p>
                  </div>

                  <button
                    type="button"
                    onClick={() => setShowQrModal(true)}
                    className="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-emerald-300 border border-slate-700 transition"
                  >
                    <QrCode className="w-4 h-4" />
                    Simulate QR Scan
                  </button>
                </div>

                {/* Quick-Load Test Presets */}
                <div className="mb-5">
                  <label className="block text-xs font-semibold uppercase tracking-wider text-slate-400 mb-2">
                    1-Click Hackathon Test Presets
                  </label>
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                    {UPI_PRESETS.map((preset) => {
                      const isSelected = vpaInput.toLowerCase() === preset.vpa.toLowerCase();
                      return (
                        <button
                          key={preset.id}
                          type="button"
                          onClick={() => applyPreset(preset)}
                          className={`text-left p-3 rounded-xl border transition flex items-center justify-between gap-2 ${
                            isSelected
                              ? 'bg-slate-800 border-emerald-500/60 shadow-sm'
                              : 'bg-slate-950/60 border-slate-800 hover:border-slate-700'
                          }`}
                        >
                          <div className="min-w-0">
                            <div className="text-xs font-bold text-white truncate">
                              {preset.label}
                            </div>
                            <div className="text-[11px] text-slate-400 font-mono truncate">
                              {preset.vpa}
                            </div>
                          </div>
                          <span
                            className={`shrink-0 px-2 py-0.5 rounded text-[10px] font-bold ${
                              preset.tag === 'SAFE'
                                ? 'bg-emerald-500/15 text-emerald-300 border border-emerald-500/30'
                                : 'bg-rose-500/15 text-rose-300 border border-rose-500/30'
                            }`}
                          >
                            {preset.tag}
                          </span>
                        </button>
                      );
                    })}
                  </div>
                </div>

                {/* Form Inputs */}
                <div className="space-y-4">
                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                    <div className="sm:col-span-2">
                      <label className="block text-xs font-semibold text-slate-300 mb-1.5">
                        Recipient UPI ID (VPA) or Phone Handle
                      </label>
                      <input
                        type="text"
                        value={vpaInput}
                        onChange={(e) => setVpaInput(e.target.value)}
                        placeholder="e.g. merchant@okicici or rbi.kyc.refund@ybl"
                        className="w-full px-3.5 py-2.5 rounded-xl bg-slate-950 border border-slate-700 text-sm text-white font-mono focus:outline-none focus:border-emerald-500"
                      />
                    </div>
                    <div>
                      <label className="block text-xs font-semibold text-slate-300 mb-1.5">
                        Amount (₹ INR)
                      </label>
                      <input
                        type="number"
                        min="1"
                        value={amountInput}
                        onChange={(e) => setAmountInput(e.target.value)}
                        className="w-full px-3.5 py-2.5 rounded-xl bg-slate-950 border border-slate-700 text-sm text-white font-mono focus:outline-none focus:border-emerald-500"
                      />
                    </div>
                  </div>

                  {/* Collect / Receive Money Trap Toggle */}
                  <div className="p-3.5 rounded-xl bg-slate-950/90 border border-slate-800 flex items-center justify-between gap-4">
                    <div>
                      <div className="text-sm font-semibold text-white">
                        Is this a &ldquo;Collect / Receive Money&rdquo; request?
                      </div>
                      <p className="text-xs text-slate-400">
                        Scammers send Collect links claiming you will receive cashback or OLX payment.
                      </p>
                    </div>
                    <button
                      type="button"
                      onClick={() => setIsCollectRequest(!isCollectRequest)}
                      className={`relative inline-flex h-7 w-12 shrink-0 cursor-pointer rounded-full border-2 border-transparent transition-colors duration-200 ease-in-out ${
                        isCollectRequest ? 'bg-rose-600' : 'bg-slate-700'
                      }`}
                      role="switch"
                      aria-checked={isCollectRequest}
                    >
                      <span
                        className={`pointer-events-none inline-block h-6 w-6 transform rounded-full bg-white shadow transition duration-200 ease-in-out ${
                          isCollectRequest ? 'translate-x-5' : 'translate-x-0'
                        }`}
                      />
                    </button>
                  </div>

                  {/* Decoded QR URI Strip */}
                  <div className="p-3 rounded-xl bg-slate-950 border border-slate-800/80">
                    <div className="flex items-center justify-between text-[11px] text-slate-400 mb-1">
                      <span className="font-semibold uppercase tracking-wider">
                        Decoded UPI Intent URI
                      </span>
                      <span className="text-emerald-400 font-mono">Sub-200ms Heuristic + ML</span>
                    </div>
                    <code className="block text-xs text-slate-300 font-mono break-all">
                      {`upi://${isCollectRequest ? 'collect' : 'pay'}?pa=${
                        vpaInput || 'unknown'
                      }&am=${amountInput || '0'}&cu=INR`}
                    </code>
                  </div>
                </div>
              </div>

              {/* Live Community Threat Graph Feed */}
              <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-5">
                <div className="flex items-center justify-between mb-3">
                  <h3 className="text-sm font-bold text-white flex items-center gap-2">
                    <Flag className="w-4 h-4 text-rose-400" />
                    Live Community Mule &amp; Scam VPA Ledger
                  </h3>
                  <span className="text-[11px] text-slate-400">
                    Click any VPA to test in scanner
                  </span>
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                  {communityThreats.map((item) => (
                    <button
                      key={item.vpa}
                      type="button"
                      onClick={() => {
                        setVpaInput(item.vpa);
                        setIsCollectRequest(true);
                      }}
                      className="flex items-center justify-between p-2.5 rounded-xl bg-slate-950/80 hover:bg-slate-800/80 border border-slate-800 text-left transition"
                    >
                      <div className="min-w-0">
                        <div className="text-xs font-mono font-semibold text-rose-300 truncate">
                          {item.vpa}
                        </div>
                        <div className="text-[11px] text-slate-400 truncate">
                          {item.category} • {item.lastReported}
                        </div>
                      </div>
                      <span className="shrink-0 ml-2 px-2 py-0.5 rounded-full text-[10px] font-bold bg-rose-500/15 text-rose-300 border border-rose-500/30">
                        {item.reports} flags
                      </span>
                    </button>
                  ))}
                </div>
              </div>
            </div>

            {/* RIGHT COLUMN: RISK GAUGE, VERDICT, VOICE ALERT & GUARDIAN CO-SIGN (5 cols) */}
            <div className="lg:col-span-5 space-y-6">
              {/* Verdict & Animated Risk Gauge Card */}
              <div
                className={`rounded-2xl p-6 border shadow-xl transition-colors ${
                  scanResult.level === 'DANGER'
                    ? 'bg-gradient-to-b from-rose-950/60 to-slate-900 border-rose-500/50'
                    : scanResult.level === 'WARNING'
                    ? 'bg-gradient-to-b from-amber-950/50 to-slate-900 border-amber-500/50'
                    : 'bg-gradient-to-b from-emerald-950/50 to-slate-900 border-emerald-500/50'
                }`}
              >
                {/* Top Status Banner */}
                <div className="flex items-center justify-between gap-2 mb-5">
                  <span
                    className={`inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold uppercase tracking-wider ${
                      scanResult.level === 'DANGER'
                        ? 'bg-rose-500/20 text-rose-300 border border-rose-500/40'
                        : scanResult.level === 'WARNING'
                        ? 'bg-amber-500/20 text-amber-300 border border-amber-500/40'
                        : 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/40'
                    }`}
                  >
                    {scanResult.level === 'DANGER' && <ShieldAlert className="w-4 h-4" />}
                    {scanResult.level === 'WARNING' && <AlertTriangle className="w-4 h-4" />}
                    {scanResult.level === 'SAFE' && <ShieldCheck className="w-4 h-4" />}
                    {scanResult.level === 'DANGER'
                      ? lang === 'hi'
                        ? 'उच्च जोखिम • भुगतान रोकें'
                        : 'HIGH SCAM RISK • DO NOT PAY'
                      : scanResult.level === 'WARNING'
                      ? lang === 'hi'
                        ? 'संदिग्ध • सावधानी बरतें'
                        : 'CAUTION • VERIFY RECIPIENT'
                      : lang === 'hi'
                      ? 'सुरक्षित लेनदेन'
                      : 'VERIFIED SAFE TO PROCEED'}
                  </span>

                  {/* Web Speech API Voice Button */}
                  <button
                    type="button"
                    onClick={() => (isSpeaking ? stopSpeaking() : speakAlert())}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-slate-900/90 hover:bg-slate-800 text-xs font-semibold text-white border border-slate-700 transition"
                  >
                    {isSpeaking ? (
                      <>
                        <VolumeX className="w-4 h-4 text-rose-400" />
                        Stop Voice
                      </>
                    ) : (
                      <>
                        <Volume2 className="w-4 h-4 text-emerald-400" />
                        {lang === 'hi' ? 'हिंदी अलर्ट सुनें' : 'Speak Alert'}
                      </>
                    )}
                  </button>
                </div>

                {/* SVG Radial Risk Gauge */}
                <div className="flex flex-col items-center justify-center my-4">
                  <div className="relative w-48 h-28 flex items-end justify-center">
                    <svg viewBox="0 0 200 110" className="w-full h-full overflow-visible">
                      {/* Background Arc */}
                      <path
                        d="M 20 100 A 80 80 0 0 1 180 100"
                        fill="none"
                        stroke="#1e293b"
                        strokeWidth="16"
                        strokeLinecap="round"
                      />
                      {/* Active Score Arc */}
                      <path
                        d="M 20 100 A 80 80 0 0 1 180 100"
                        fill="none"
                        stroke={
                          scanResult.level === 'DANGER'
                            ? '#f43f5e'
                            : scanResult.level === 'WARNING'
                            ? '#f59e0b'
                            : '#10b981'
                        }
                        strokeWidth="16"
                        strokeLinecap="round"
                        strokeDasharray="251.2"
                        strokeDashoffset={251.2 - (251.2 * scanResult.score) / 100}
                        className="transition-all duration-500 ease-out"
                      />
                    </svg>
                    <div className="absolute bottom-0 text-center">
                      <div className="text-4xl font-extrabold text-white tracking-tight">
                        {scanResult.score}
                        <span className="text-base font-normal text-slate-400">/100</span>
                      </div>
                      <div className="text-[11px] font-semibold uppercase tracking-wider text-slate-400">
                        Fraud Risk Score
                      </div>
                    </div>
                  </div>
                </div>

                {/* Golden Rule Reminder for Collect Requests */}
                {isCollectRequest && (
                  <div className="mt-4 p-3 rounded-xl bg-rose-500/15 border border-rose-500/40 text-xs text-rose-200 flex items-start gap-2.5">
                    <Lock className="w-4 h-4 text-rose-400 shrink-0 mt-0.5" />
                    <div>
                      <strong>UPI Golden Rule:</strong>{' '}
                      {lang === 'hi'
                        ? 'पैसे प्राप्त करने के लिए कभी भी UPI पिन की आवश्यकता नहीं होती। पिन डालने से आपके खाते से पैसे कट जाएंगे।'
                        : 'You NEVER enter a UPI PIN to receive money. Approving this Collect request will deduct ₹' +
                          (Number(amountInput) || 0).toLocaleString('en-IN') +
                          ' from your account.'}
                    </div>
                  </div>
                )}

                {/* Feature Breakdown List */}
                <div className="mt-5 space-y-2.5">
                  <div className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                    Explainable AI Risk Signals
                  </div>
                  {scanResult.reasons.map((reason, idx) => (
                    <div
                      key={idx}
                      className="p-3 rounded-xl bg-slate-950/80 border border-slate-800/90 flex items-start gap-2.5"
                    >
                      {reason.severity === 'critical' || reason.severity === 'high' ? (
                        <XCircle className="w-4 h-4 text-rose-400 shrink-0 mt-0.5" />
                      ) : reason.severity === 'medium' ? (
                        <AlertTriangle className="w-4 h-4 text-amber-400 shrink-0 mt-0.5" />
                      ) : (
                        <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                      )}
                      <div>
                        <div className="text-xs font-bold text-white">{reason.title}</div>
                        <p className="text-[11px] text-slate-400 mt-0.5 leading-relaxed">
                          {reason.detail}
                        </p>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* SENIOR GUARDIAN CO-SIGN CARD (Triggers when Amount > ₹5,000 OR Risk Score > 60) */}
              {needsGuardianCoSign && (
                <div className="bg-slate-900 border-2 border-amber-500/50 rounded-2xl p-5 shadow-lg">
                  <div className="flex items-start justify-between gap-2 mb-3">
                    <div className="flex items-center gap-2.5">
                      <div className="w-9 h-9 rounded-xl bg-amber-500/20 border border-amber-500/40 flex items-center justify-center">
                        <UserCheck className="w-5 h-5 text-amber-300" />
                      </div>
                      <div>
                        <h3 className="text-sm font-bold text-white">
                          Senior Guardian Co-Sign Triggered
                        </h3>
                        <p className="text-[11px] text-amber-300">
                          {Number(amountInput) > 5000 && scanResult.score > 60
                            ? 'High Risk Score (>60) & High Value (>₹5,000)'
                            : Number(amountInput) > 5000
                            ? 'High-Value Transfer (>₹5,000)'
                            : 'Elevated Scam Risk Score (>60)'}
                        </p>
                      </div>
                    </div>
                    <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-amber-500/20 text-amber-200">
                      FAMILY SHIELD
                    </span>
                  </div>

                  <p className="text-xs text-slate-300 leading-relaxed mb-4">
                    To protect vulnerable users from coercion or panic transfers, an instant co-sign
                    request is dispatched to trusted guardian{' '}
                    <strong className="text-white">Rohan Verma (+91-98XXX-XX410)</strong>.
                  </p>

                  {guardianStatus === 'pending' && (
                    <div className="grid grid-cols-2 gap-2.5">
                      <button
                        type="button"
                        onClick={() => setGuardianStatus('blocked')}
                        className="py-2.5 px-3 rounded-xl bg-rose-600 hover:bg-rose-500 text-white text-xs font-bold flex items-center justify-center gap-1.5 transition"
                      >
                        <ShieldOff className="w-4 h-4" />
                        Guardian: Block
                      </button>
                      <button
                        type="button"
                        onClick={() => setGuardianStatus('approved')}
                        className="py-2.5 px-3 rounded-xl bg-slate-800 hover:bg-slate-700 text-emerald-300 border border-slate-700 text-xs font-bold flex items-center justify-center gap-1.5 transition"
                      >
                        <CheckCircle2 className="w-4 h-4" />
                        Guardian: Approve
                      </button>
                    </div>
                  )}

                  {guardianStatus === 'blocked' && (
                    <div className="p-3 rounded-xl bg-rose-500/20 border border-rose-500/40 text-xs text-rose-200 flex items-center justify-between">
                      <span>
                        <strong>Transfer Frozen:</strong> Blocked by Trusted Guardian.
                      </span>
                      <button
                        type="button"
                        onClick={() => setGuardianStatus('pending')}
                        className="underline font-semibold ml-2"
                      >
                        Reset
                      </button>
                    </div>
                  )}

                  {guardianStatus === 'approved' && (
                    <div className="p-3 rounded-xl bg-emerald-500/20 border border-emerald-500/40 text-xs text-emerald-200 flex items-center justify-between">
                      <span>
                        <strong>Co-Signed:</strong> Guardian verified recipient safety.
                      </span>
                      <button
                        type="button"
                        onClick={() => setGuardianStatus('pending')}
                        className="underline font-semibold ml-2"
                      >
                        Reset
                      </button>
                    </div>
                  )}
                </div>
              )}
            </div>
          </div>
        )}

        {/* -------------------------------------------------------------------
            MODULE 2: SMS & LINK PHISHING DETECTOR
        ------------------------------------------------------------------- */}
        {activeTab === 'sms' && (
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
            <div className="lg:col-span-7 bg-slate-900/80 border border-slate-800 rounded-2xl p-5 sm:p-6 shadow-xl">
              <h2 className="text-lg sm:text-xl font-bold text-white flex items-center gap-2 mb-1">
                <MessageSquareWarning className="w-5 h-5 text-amber-400" />
                SMS, WhatsApp &amp; Phishing Link Inspector
              </h2>
              <p className="text-xs sm:text-sm text-slate-400 mb-4">
                Paste any suspicious payment message, electricity warning, or courier SMS to detect
                social-engineering triggers and malicious URLs.
              </p>

              {/* Sample Buttons */}
              <div className="mb-4">
                <span className="block text-xs font-semibold uppercase tracking-wider text-slate-400 mb-2">
                  Load Synthetic SMS Test Samples
                </span>
                <div className="flex flex-wrap gap-2">
                  {SMS_SAMPLES.map((sample) => (
                    <button
                      key={sample.id}
                      type="button"
                      onClick={() => setSmsText(sample.text)}
                      className={`px-3 py-1.5 rounded-xl text-xs font-semibold border transition ${
                        smsText === sample.text
                          ? 'bg-slate-800 text-white border-emerald-500/60'
                          : 'bg-slate-950 text-slate-300 border-slate-800 hover:border-slate-700'
                      }`}
                    >
                      {sample.label}
                    </button>
                  ))}
                </div>
              </div>

              <textarea
                rows={5}
                value={smsText}
                onChange={(e) => setSmsText(e.target.value)}
                placeholder="Paste suspicious SMS or WhatsApp message here..."
                className="w-full p-4 rounded-xl bg-slate-950 border border-slate-700 text-sm text-slate-100 leading-relaxed focus:outline-none focus:border-emerald-500"
              />

              <div className="mt-3 flex items-center justify-between text-xs text-slate-400">
                <span>NLP Pattern Engine: DistilBERT + Regex Heuristics (Simulated)</span>
                <button
                  type="button"
                  onClick={() => setSmsText('')}
                  className="text-slate-400 hover:text-white underline"
                >
                  Clear Text
                </button>
              </div>
            </div>

            {/* Right Analysis Result */}
            <div className="lg:col-span-5">
              {smsResult ? (
                <div
                  className={`rounded-2xl p-6 border shadow-xl ${
                    smsResult.verdict === 'PHISHING'
                      ? 'bg-gradient-to-b from-rose-950/60 to-slate-900 border-rose-500/50'
                      : smsResult.verdict === 'SUSPICIOUS'
                      ? 'bg-gradient-to-b from-amber-950/50 to-slate-900 border-amber-500/50'
                      : 'bg-gradient-to-b from-emerald-950/50 to-slate-900 border-emerald-500/50'
                  }`}
                >
                  <div className="flex items-center justify-between mb-4">
                    <span
                      className={`px-3 py-1 rounded-full text-xs font-bold uppercase tracking-wider ${
                        smsResult.verdict === 'PHISHING'
                          ? 'bg-rose-500/20 text-rose-300 border border-rose-500/40'
                          : smsResult.verdict === 'SUSPICIOUS'
                          ? 'bg-amber-500/20 text-amber-300 border border-amber-500/40'
                          : 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/40'
                      }`}
                    >
                      {smsResult.verdict === 'PHISHING'
                        ? 'PHISHING SCAM DETECTED'
                        : smsResult.verdict === 'SUSPICIOUS'
                        ? 'SUSPICIOUS MESSAGE'
                        : 'LOOKS LIKE LEGITIMATE ALERT'}
                    </span>
                    <div className="text-right">
                      <span className="text-2xl font-extrabold text-white">
                        {smsResult.score}%
                      </span>
                      <span className="block text-[10px] uppercase text-slate-400">
                        Threat Confidence
                      </span>
                    </div>
                  </div>

                  {smsResult.triggers.length > 0 ? (
                    <div className="space-y-3 mt-4">
                      <div className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                        Detected Red-Flag Triggers ({smsResult.triggers.length})
                      </div>
                      {smsResult.triggers.map((t, idx) => (
                        <div
                          key={idx}
                          className="p-3.5 rounded-xl bg-slate-950/90 border border-rose-500/30"
                        >
                          <div className="text-xs font-bold text-rose-300">{t.label}</div>
                          <div className="mt-1 inline-block px-2 py-0.5 rounded bg-rose-500/15 text-[11px] font-mono text-rose-200">
                            Matched: &ldquo;{t.matched}&rdquo;
                          </div>
                          <p className="text-xs text-slate-300 mt-1.5">{t.tip}</p>
                        </div>
                      ))}
                    </div>
                  ) : (
                    <div className="p-4 rounded-xl bg-slate-950/80 border border-emerald-500/30 text-xs text-emerald-200">
                      <strong>No Phishing Triggers Found:</strong> This message follows standard
                      informational bank alert formatting with no external APK downloads or panic
                      links.
                    </div>
                  )}

                  <div className="mt-5 p-3.5 rounded-xl bg-slate-950 border border-slate-800 text-xs text-slate-300">
                    <strong className="text-white block mb-1">Recommended Safe Action:</strong>
                    {smsResult.verdict === 'SAFE'
                      ? 'No action required unless you do not recognize the transaction. If unrecognized, dial your bank’s official 1800 number.'
                      : 'Do NOT click any link, do NOT install any .apk file, and do NOT call numbers listed inside the SMS. Forward spam SMS to 1909 (TRAI Chakshu).'}
                  </div>
                </div>
              ) : (
                <div className="bg-slate-900 border border-slate-800 rounded-2xl p-8 text-center text-slate-400 text-sm">
                  Paste or select an SMS sample on the left to inspect for phishing indicators.
                </div>
              )}
            </div>
          </div>
        )}

        {/* -------------------------------------------------------------------
            MODULE 3: SCAM SANDBOX DOJO (INTERACTIVE AWARENESS SIMULATOR)
        ------------------------------------------------------------------- */}
        {activeTab === 'dojo' && (
          <div className="space-y-6">
            {/* Dojo Header & Cyber Immunity Meter */}
            <div className="bg-slate-900/90 border border-slate-800 rounded-2xl p-5 sm:p-6 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div>
                <h2 className="text-lg sm:text-xl font-bold text-white flex items-center gap-2">
                  <GraduationCap className="w-6 h-6 text-emerald-400" />
                  Scam Sandbox Dojo — Practice Without Losing a Rupee
                </h2>
                <p className="text-xs sm:text-sm text-slate-400 mt-0.5">
                  Experience realistic Indian UPI scam simulations and build muscle memory against
                  psychological manipulation.
                </p>
              </div>

              <div className="flex items-center gap-4 bg-slate-950 px-4 py-3 rounded-xl border border-slate-800 shrink-0">
                <div>
                  <div className="text-[11px] uppercase tracking-wider text-slate-400 font-semibold">
                    Cyber Immunity Score
                  </div>
                  <div className="text-2xl font-extrabold text-emerald-400">
                    {dojoStats.immunityScore}%{' '}
                    <span className="text-xs font-normal text-slate-400">
                      ({dojoStats.correctCount}/{DOJO_SCENARIOS.length} Defended)
                    </span>
                  </div>
                </div>
                <Award
                  className={`w-9 h-9 ${
                    dojoStats.immunityScore >= 75 ? 'text-amber-400' : 'text-slate-600'
                  }`}
                />
              </div>
            </div>

            {/* Scenario Stepper Pills */}
            <div className="flex flex-wrap gap-2">
              {DOJO_SCENARIOS.map((scen, idx) => {
                const ans = selectedAnswers[scen.id];
                const isRight = scen.options.find((o) => o.id === ans)?.isCorrect;
                return (
                  <button
                    key={scen.id}
                    type="button"
                    onClick={() => setScenarioIdx(idx)}
                    className={`px-3.5 py-2 rounded-xl text-xs font-bold border flex items-center gap-2 transition ${
                      scenarioIdx === idx
                        ? 'bg-slate-800 text-white border-emerald-500'
                        : 'bg-slate-900/70 text-slate-400 border-slate-800 hover:text-white'
                    }`}
                  >
                    <span>#{idx + 1}</span>
                    <span className="hidden sm:inline">{scen.title.split(': ')[1]}</span>
                    {ans &&
                      (isRight ? (
                        <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                      ) : (
                        <XCircle className="w-3.5 h-3.5 text-rose-400" />
                      ))}
                  </button>
                );
              })}
            </div>

            {/* Active Scenario Simulation Card */}
            {(() => {
              const current = DOJO_SCENARIOS[scenarioIdx];
              const chosenId = selectedAnswers[current.id];
              const chosenOption = current.options.find((o) => o.id === chosenId);

              return (
                <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
                  {/* Realistic Phone Mockup */}
                  <div className="lg:col-span-5 flex justify-center">
                    <div className="w-full max-w-sm rounded-[2rem] bg-slate-950 border-4 border-slate-800 p-5 shadow-2xl">
                      <div className="w-16 h-1.5 bg-slate-800 rounded-full mx-auto mb-4" />
                      <div className="flex items-center justify-between text-[11px] text-slate-400 pb-3 border-b border-slate-800">
                        <span className="font-semibold text-emerald-400">{current.channel}</span>
                        <span>100% Synthetic Sim</span>
                      </div>

                      <div className="mt-4 space-y-3">
                        <div className="text-xs font-semibold text-slate-300">
                          From: <span className="text-white">{current.sender}</span>
                        </div>
                        <div className="p-3.5 rounded-2xl rounded-tl-none bg-slate-900 border border-slate-800 text-xs sm:text-sm text-slate-100 leading-relaxed">
                          {current.message}
                        </div>
                        <div className="p-3 rounded-xl bg-amber-500/10 border border-amber-500/30">
                          <div className="text-[10px] font-bold uppercase tracking-wider text-amber-300 mb-1">
                            Attached Payload / Prompt
                          </div>
                          <code className="text-[11px] text-amber-100 font-mono break-all">
                            {current.payloadPreview}
                          </code>
                        </div>
                      </div>
                    </div>
                  </div>

                  {/* Decision & Psychological Breakdown */}
                  <div className="lg:col-span-7 bg-slate-900/80 border border-slate-800 rounded-2xl p-6 flex flex-col justify-between">
                    <div>
                      <div className="flex items-center justify-between gap-2 mb-2">
                        <span className="px-2.5 py-0.5 rounded-md text-[11px] font-bold bg-slate-800 text-emerald-300 border border-slate-700">
                          {current.difficulty} Drill
                        </span>
                        <span className="text-xs text-slate-400">
                          Scenario {scenarioIdx + 1} of {DOJO_SCENARIOS.length}
                        </span>
                      </div>
                      <h3 className="text-xl font-bold text-white mb-4">{current.title}</h3>

                      <div className="text-xs font-semibold uppercase tracking-wider text-slate-400 mb-3">
                        How do you respond?
                      </div>

                      <div className="space-y-3">
                        {current.options.map((opt) => {
                          const isSelected = chosenId === opt.id;
                          let styleClass =
                            'bg-slate-950/90 border-slate-800 hover:border-slate-600 text-slate-200';
                          if (chosenId) {
                            if (opt.isCorrect) {
                              styleClass =
                                'bg-emerald-950/60 border-emerald-500 text-emerald-100';
                            } else if (isSelected && !opt.isCorrect) {
                              styleClass = 'bg-rose-950/60 border-rose-500 text-rose-100';
                            } else {
                              styleClass = 'bg-slate-950/40 border-slate-800/60 text-slate-500';
                            }
                          }

                          return (
                            <button
                              key={opt.id}
                              type="button"
                              onClick={() =>
                                setSelectedAnswers((prev) => ({ ...prev, [current.id]: opt.id }))
                              }
                              className={`w-full text-left p-4 rounded-xl border text-sm font-medium transition flex items-center justify-between gap-3 ${styleClass}`}
                            >
                              <span>{opt.text}</span>
                              {chosenId && opt.isCorrect && (
                                <CheckCircle2 className="w-5 h-5 text-emerald-400 shrink-0" />
                              )}
                              {chosenId && isSelected && !opt.isCorrect && (
                                <XCircle className="w-5 h-5 text-rose-400 shrink-0" />
                              )}
                            </button>
                          );
                        })}
                      </div>

                      {/* Immediate Feedback Banner */}
                      {chosenOption && (
                        <div
                          className={`mt-5 p-4 rounded-xl border ${
                            chosenOption.isCorrect
                              ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-100'
                              : 'bg-rose-500/15 border-rose-500/40 text-rose-100'
                          }`}
                        >
                          <p className="text-xs sm:text-sm font-semibold leading-relaxed">
                            {chosenOption.feedback}
                          </p>
                          <div className="mt-2 pt-2 border-t border-white/10 text-xs text-slate-300">
                            <strong>Psychological Trigger Used:</strong> {current.psychology}
                          </div>
                        </div>
                      )}
                    </div>

                    <div className="mt-6 pt-4 border-t border-slate-800 flex items-center justify-between">
                      <button
                        type="button"
                        onClick={() => setSelectedAnswers({})}
                        className="inline-flex items-center gap-1.5 text-xs text-slate-400 hover:text-white"
                      >
                        <RefreshCw className="w-3.5 h-3.5" />
                        Reset All Drills
                      </button>

                      <button
                        type="button"
                        onClick={() =>
                          setScenarioIdx((prev) => (prev + 1) % DOJO_SCENARIOS.length)
                        }
                        className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold transition"
                      >
                        Next Scenario
                        <ArrowRight className="w-4 h-4" />
                      </button>
                    </div>
                  </div>
                </div>
              );
            })()}
          </div>
        )}

        {/* -------------------------------------------------------------------
            MODULE 4: 1-TAP 1930 CYBER SOS & EVIDENCE PACKET GENERATOR
        ------------------------------------------------------------------- */}
        {activeTab === 'sos' && (
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
            {/* Left Intake Form */}
            <div className="lg:col-span-6 bg-slate-900/90 border border-slate-800 rounded-2xl p-5 sm:p-6 shadow-xl">
              <div className="flex flex-wrap items-center justify-between gap-2 mb-4">
                <div>
                  <h2 className="text-lg sm:text-xl font-bold text-white flex items-center gap-2">
                    <Siren className="w-5 h-5 text-rose-400" />
                    1-Tap 1930 Cyber SOS &amp; Freeze Packet
                  </h2>
                  <p className="text-xs text-slate-400 mt-0.5">
                    Rapidly assemble UTR &amp; beneficiary VPA evidence during the critical Golden
                    Hour.
                  </p>
                </div>

                <button
                  type="button"
                  onClick={fillSampleSos}
                  className="px-3 py-1.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-amber-300 border border-slate-700 transition"
                >
                  Fill Sample Incident
                </button>
              </div>

              <form onSubmit={handleGenerateSosPacket} className="space-y-4">
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3.5">
                  <div>
                    <label className="block text-xs font-semibold text-slate-300 mb-1">
                      Complainant Name (Dummy)
                    </label>
                    <input
                      type="text"
                      required
                      value={sosForm.victimName}
                      onChange={(e) => setSosForm({ ...sosForm, victimName: e.target.value })}
                      placeholder="e.g. Aarav Sharma"
                      className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-sm text-white focus:outline-none focus:border-rose-500"
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-semibold text-slate-300 mb-1">
                      Your Bank Name
                    </label>
                    <input
                      type="text"
                      required
                      value={sosForm.bankName}
                      onChange={(e) => setSosForm({ ...sosForm, bankName: e.target.value })}
                      placeholder="e.g. SBI / HDFC / ICICI"
                      className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-sm text-white focus:outline-none focus:border-rose-500"
                    />
                  </div>
                </div>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3.5">
                  <div>
                    <label className="block text-xs font-semibold text-slate-300 mb-1">
                      12-Digit UPI UTR / Ref Number
                    </label>
                    <input
                      type="text"
                      required
                      value={sosForm.utrNumber}
                      onChange={(e) => setSosForm({ ...sosForm, utrNumber: e.target.value })}
                      placeholder="e.g. 635190482711"
                      className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-sm text-white font-mono focus:outline-none focus:border-rose-500"
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-semibold text-slate-300 mb-1">
                      Amount Lost (₹ INR)
                    </label>
                    <input
                      type="number"
                      required
                      value={sosForm.amountLost}
                      onChange={(e) => setSosForm({ ...sosForm, amountLost: e.target.value })}
                      placeholder="e.g. 14500"
                      className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-sm text-white font-mono focus:outline-none focus:border-rose-500"
                    />
                  </div>
                </div>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3.5">
                  <div>
                    <label className="block text-xs font-semibold text-slate-300 mb-1">
                      Scammer UPI ID (VPA)
                    </label>
                    <input
                      type="text"
                      required
                      value={sosForm.scammerVpa}
                      onChange={(e) => setSosForm({ ...sosForm, scammerVpa: e.target.value })}
                      placeholder="e.g. fast.refund.kyc@ybl"
                      className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-sm text-white font-mono focus:outline-none focus:border-rose-500"
                    />
                  </div>
                  <div>
                    <label className="block text-xs font-semibold text-slate-300 mb-1">
                      Scam Category
                    </label>
                    <select
                      value={sosForm.incidentType}
                      onChange={(e) => setSosForm({ ...sosForm, incidentType: e.target.value })}
                      className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-sm text-white focus:outline-none focus:border-rose-500"
                    >
                      <option>Fake KYC / Collect Request Scam</option>
                      <option>OLX / Marketplace QR Code Trap</option>
                      <option>Screen-Sharing / APK Malware</option>
                      <option>Digital Arrest / Impersonation</option>
                    </select>
                  </div>
                </div>

                {/* Live Community Threat Ledger Sync Toggle */}
                <label className="flex items-start gap-3 p-3.5 rounded-xl bg-slate-950 border border-slate-800 cursor-pointer">
                  <input
                    type="checkbox"
                    checked={sosForm.addToCommunityLedger}
                    onChange={(e) =>
                      setSosForm({ ...sosForm, addToCommunityLedger: e.target.checked })
                    }
                    className="mt-1 rounded border-slate-600 text-rose-500 focus:ring-rose-500"
                  />
                  <div className="text-xs">
                    <span className="font-bold text-white block">
                      Broadcast Scammer VPA to Live Community Threat Graph
                    </span>
                    <span className="text-slate-400">
                      Immediately warns other FraudShield users scanning this VPA in Tab 1.
                    </span>
                  </div>
                </label>

                <button
                  type="submit"
                  className="w-full py-3 px-4 rounded-xl bg-rose-600 hover:bg-rose-500 text-white font-bold text-sm shadow-lg shadow-rose-950/60 flex items-center justify-center gap-2 transition"
                >
                  <Siren className="w-4 h-4" />
                  Generate 1930 Evidence Packet &amp; Flag VPA
                </button>
              </form>
            </div>

            {/* Right Generated Packet & Golden Hour Action Checklist */}
            <div className="lg:col-span-6 space-y-5">
              {/* Golden Hour Freeze Protocol */}
              <div className="bg-rose-950/40 border border-rose-500/40 rounded-2xl p-4">
                <div className="flex items-center gap-2 text-rose-300 font-bold text-sm mb-2">
                  <PhoneCall className="w-4 h-4" />
                  Golden-Hour Emergency Checklist (First 60 Minutes)
                </div>
                <ol className="list-decimal list-inside text-xs text-rose-100/90 space-y-1.5">
                  <li>
                    Dial <strong>1930</strong> (National Cybercrime Helpline) immediately with your
                    12-digit UTR number to place a lien on the scammer’s account.
                  </li>
                  <li>
                    File the formal complaint at <strong>cybercrime.gov.in</strong> attaching the
                    evidence packet below.
                  </li>
                  <li>
                    Notify your bank’s Nodal Officer within 3 days to preserve zero/limited customer
                    liability under RBI guidelines.
                  </li>
                </ol>
              </div>

              {ledgerSyncedBanner && (
                <div className="p-3.5 rounded-xl bg-emerald-500/15 border border-emerald-500/40 text-xs text-emerald-200 flex items-center justify-between gap-2">
                  <span>
                    <strong>Threat Graph Updated!</strong>{' '}
                    <code className="font-mono">{sosForm.scammerVpa}</code> is now flagged across
                    FraudShield.
                  </span>
                  <button
                    type="button"
                    onClick={() => {
                      setVpaInput(sosForm.scammerVpa);
                      setActiveTab('scanner');
                    }}
                    className="shrink-0 px-2.5 py-1 rounded-lg bg-emerald-600 text-white font-bold hover:bg-emerald-500"
                  >
                    Test in Scanner →
                  </button>
                </div>
              )}

              {/* Generated Packet Output */}
              <div className="bg-slate-900 border border-slate-800 rounded-2xl p-5">
                <div className="flex items-center justify-between gap-2 mb-3">
                  <span className="text-xs font-bold uppercase tracking-wider text-slate-400">
                    Formatted 1930 &amp; Bank Escalation Dossier
                  </span>
                  {generatedPacket && (
                    <div className="flex items-center gap-2">
                      <button
                        type="button"
                        onClick={handleCopyPacket}
                        className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-white border border-slate-700"
                      >
                        {copiedPacket ? (
                          <>
                            <Check className="w-3.5 h-3.5 text-emerald-400" />
                            Copied
                          </>
                        ) : (
                          <>
                            <Copy className="w-3.5 h-3.5" />
                            Copy
                          </>
                        )}
                      </button>
                      <button
                        type="button"
                        onClick={handleDownloadPacket}
                        className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-xs font-semibold text-white"
                      >
                        <Download className="w-3.5 h-3.5" />
                        Download .TXT
                      </button>
                    </div>
                  )}
                </div>

                {generatedPacket ? (
                  <pre className="p-4 rounded-xl bg-slate-950 border border-slate-800 text-[11px] sm:text-xs text-emerald-200 font-mono whitespace-pre-wrap overflow-x-auto leading-relaxed">
                    {generatedPacket}
                  </pre>
                ) : (
                  <div className="p-10 rounded-xl bg-slate-950/70 border border-dashed border-slate-800 text-center text-xs text-slate-500">
                    Fill the incident form (or click &ldquo;Fill Sample Incident&rdquo;) and press{' '}
                    <strong className="text-slate-300">Generate 1930 Evidence Packet</strong> to
                    create a ready-to-submit cybercrime dossier.
                  </div>
                )}
              </div>
            </div>
          </div>
        )}
      </main>

      {/* =====================================================================
          SIMULATED QR PAYLOAD SCANNER MODAL
      ===================================================================== */}
      {showQrModal && (
        <div className="fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="bg-slate-900 border border-slate-700 rounded-2xl max-w-md w-full p-6 shadow-2xl">
            <div className="flex items-center justify-between mb-3">
              <h3 className="text-base font-bold text-white flex items-center gap-2">
                <QrCode className="w-5 h-5 text-emerald-400" />
                Simulate UPI QR Code Payload
              </h3>
              <button
                type="button"
                onClick={() => setShowQrModal(false)}
                className="text-slate-400 hover:text-white text-sm"
              >
                ✕
              </button>
            </div>
            <p className="text-xs text-slate-400 mb-3">
              Paste any raw <code className="text-emerald-300">upi://pay</code> or{' '}
              <code className="text-rose-300">upi://collect</code> QR string to decode and score it
              instantly:
            </p>
            <textarea
              rows={3}
              value={qrPayloadText}
              onChange={(e) => setQrPayloadText(e.target.value)}
              className="w-full p-3 rounded-xl bg-slate-950 border border-slate-700 text-xs text-white font-mono focus:outline-none focus:border-emerald-500 mb-4"
            />
            <div className="flex justify-end gap-2">
              <button
                type="button"
                onClick={() => setShowQrModal(false)}
                className="px-4 py-2 rounded-xl bg-slate-800 text-xs font-semibold text-slate-300 hover:text-white"
              >
                Cancel
              </button>
              <button
                type="button"
                onClick={() => handleParseQrPayload(qrPayloadText)}
                className="px-4 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-xs font-bold text-white"
              >
                Decode &amp; Analyze QR
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
