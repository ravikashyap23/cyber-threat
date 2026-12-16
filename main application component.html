export default function App() { const [activeTab, setActiveTab] = useState('scanner'); const [lang, setLang] = useState('en'); // 'en' | 'hi' const [isSpeaking, setIsSpeaking] = useState(false);

// Shared Community Threat Ledger (Updated when user submits SOS report!) const [communityThreats, setCommunityThreats] = useState(INITIAL_COMMUNITY_THREATS);

// --- TAB 1: UPI & QR SCANNER STATE --- const [vpaInput, setVpaInput] = useState('rbi.kyc.refund@ybl'); const [amountInput, setAmountInput] = useState('4999'); const [isCollectRequest, setIsCollectRequest] = useState(true); const [qrPayloadText, setQrPayloadText] = useState( 'upi://collect?pa=rbi.kyc.refund@ybl&pn=RBI%20KYC%20Refund%20Desk&am=4999&cu=INR' ); const [guardianStatus, setGuardianStatus] = useState('pending'); // 'pending' | 'approved' | 'blocked' const [showQrModal, setShowQrModal] = useState(false);

// --- TAB 2: SMS & LINK DETECTOR STATE --- const [smsText, setSmsText] = useState(SMS_SAMPLES[0].text);

// --- TAB 3: SCAM SANDBOX DOJO STATE --- const [scenarioIdx, setScenarioIdx] = useState(0); const [selectedAnswers, setSelectedAnswers] = useState({}); // { [scenarioId]: optionId }

// --- TAB 4: 1930 CYBER SOS STATE --- const [sosForm, setSosForm] = useState({ victimName: '', bankName: '', utrNumber: '', scammerVpa: '', amountLost: '', incidentType: 'Fake KYC / Collect Request Scam', incidentTime: 'Within last 30 minutes (Golden Hour)', addToCommunityLedger: true }); const [generatedPacket, setGeneratedPacket] = useState(''); const [copiedPacket, setCopiedPacket] = useState(false); const [ledgerSyncedBanner, setLedgerSyncedBanner] = useState(false);

// Reset guardian decision whenever transaction inputs change useEffect(() => { setGuardianStatus('pending'); }, [vpaInput, amountInput, isCollectRequest]);

// Stop speech synthesis on unmount useEffect(() => { return () => { if (typeof window !== 'undefined' && 'speechSynthesis' in window) { window.speechSynthesis.cancel(); } }; }, []);

// Computed Risk Analysis for Tab 1 const scanResult = useMemo( () => analyzeUpiTransaction({ vpa: vpaInput, amount: amountInput, isCollect: isCollectRequest, communityThreats }), [vpaInput, amountInput, isCollectRequest, communityThreats] );

// Computed Phishing Analysis for Tab 2 const smsResult = useMemo(() => analyzeSmsPhishing(smsText), [smsText]);

// Computed Dojo Score for Tab 3 const dojoStats = useMemo(() => { const answeredIds = Object.keys(selectedAnswers); let correct = 0; answeredIds.forEach((sId) => { const scen = DOJO_SCENARIOS.find((s) => s.id === sId); const opt = scen?.options.find((o) => o.id === selectedAnswers[sId]); if (opt?.isCorrect) correct += 1; }); const immunityScore = Math.round((correct / DOJO_SCENARIOS.length) * 100); return { answeredCount: answeredIds.length, correctCount: correct, immunityScore }; }, [selectedAnswers]);

// Web Speech API Helper (English & Hindi) const speakAlert = (customMessage) => { if (typeof window === 'undefined' || !('speechSynthesis' in window)) { return; } window.speechSynthesis.cancel();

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

const stopSpeaking = () => { if (typeof window !== 'undefined' && 'speechSynthesis' in window) { window.speechSynthesis.cancel(); setIsSpeaking(false); } };

// Load Preset in Tab 1 const applyPreset = (preset) => { setVpaInput(preset.vpa); setAmountInput(String(preset.amount)); setIsCollectRequest(preset.isCollect); setQrPayloadText(preset.qrPayload); };

// Parse raw QR URI string const handleParseQrPayload = (rawUri) => { setQrPayloadText(rawUri); try { const isCollect = rawUri.toLowerCase().startsWith('upi://collect'); const queryPart = rawUri.split('?')[1] || ''; const params = new URLSearchParams(queryPart); const pa = params.get('pa'); const am = params.get('am'); if (pa) setVpaInput(pa); if (am) setAmountInput(am); setIsCollectRequest(isCollect); setShowQrModal(false); } catch (e) { // Fallback if user types plain VPA setVpaInput(rawUri.trim()); setShowQrModal(false); } };

// Fill Sample Incident in Tab 4 const fillSampleSos = () => { setSosForm({ victimName: 'Aarav Sharma (Synthetic Demo User)', bankName: 'State Bank of India (SBI)', utrNumber: '635190482711', scammerVpa: 'fast.refund.kyc@ybl', amountLost: '14500', incidentType: 'Fake KYC / Collect Request Scam', incidentTime: '15 minutes ago (Golden Hour Active)', addToCommunityLedger: true }); };

// Generate 1930 Evidence Packet & Optionally Sync to Live Threat Ledger const handleGenerateSosPacket = (e) => { e.preventDefault(); const vpaClean = (sosForm.scammerVpa || 'unknown.scammer@upi').trim().toLowerCase(); const amt = sosForm.amountLost || '0'; const utr = sosForm.utrNumber || 'PENDING-UTR'; const timestamp = new Date().toLocaleString('en-IN', { timeZone: 'Asia/Kolkata' });
