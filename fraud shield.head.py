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
