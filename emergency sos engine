PRIORITY CLASSIFICATION:

Status: GOLDEN HOUR FUND-FREEZE REQUEST (RBI 2026 Zero/Limited Liability)
Incident Category: ${sosForm.incidentType}
Time Elapsed: ${sosForm.incidentTime}
VICTIM & TRANSACTION DETAILS (SYNTHETIC DEMO RECORD):

Complainant Name: ${sosForm.victimName || 'Citizen Complainant'}
Remitting Bank: ${sosForm.bankName || 'Primary UPI Bank'}
UPI Transaction Ref / UTR No.: ${utr}
Disputed Amount: INR ${Number(amt).toLocaleString('en-IN')}.00
SUSPECT / BENEFICIARY IDENTIFIERS:

Fraudulent UPI ID (VPA): ${vpaClean}
Action Requested: Immediate Lien Marking & Debit Freeze on Beneficiary Account
DECLARATION & STATUTORY REQUEST: I hereby report an unauthorized/fraudulent digital payment transaction referenced by UTR ${utr}. Kindly freeze the disputed funds at the beneficiary PSP/Bank level immediately under I4C Citizen Financial Cyber Frauds Reporting and Management System (CFCFRMS) protocols. ====================================================================`;

setGeneratedPacket(packet);

if (sosForm.addToCommunityLedger && vpaClean.includes('@')) { setCommunityThreats((prev) => { const exists = prev.some((item) => item.vpa.toLowerCase() === vpaClean); if (exists) { return prev.map((item) => item.vpa.toLowerCase() === vpaClean ? { ...item, reports: item.reports + 1, lastReported: 'Just now' } : item ); } return [ { vpa: vpaClean, reports: 1, category: sosForm.incidentType, lastReported: 'Just now (SOS Synced)' }, ...prev ]; }); setLedgerSyncedBanner(true); } };

const handleCopyPacket = () => { if (!generatedPacket) return; navigator.clipboard.writeText(generatedPacket); setCopiedPacket(true); setTimeout(() => setCopiedPacket(false), 2500); };

const handleDownloadPacket = () => { if (!generatedPacket) return; const blob = new Blob([generatedPacket], { type: 'text/plain;charset=utf-8' }); const url = URL.createObjectURL(blob); const a = document.createElement('a'); a.href = url; a.download = FraudShield_1930_Evidence_${sosForm.utrNumber || 'Report'}.txt; a.click(); URL.revokeObjectURL(url); };

const needsGuardianCoSign = Number(amountInput) > 5000 || scanResult.score > 60;

return (
