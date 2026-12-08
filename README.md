# مكتبة cricket_client للغة APL

مكتبة cricket_client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cricket_client`.

## التثبيت

```
عمار مكتبة تحميل cricket_client
```

أو من داخل مشروعك:

```apl
استورد cricket_client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cricket_client`، فلازم تكون متسطبة:

```
pip install cricket-client
```

## الكلمات اللي بتضيفها

**91 عنصراً عربياً** (الدوال: 58، الثوابت: 33).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كريكيت_كلينت_أنواع_اناليسيس_نتيجة` | `cricket_client.types.AnalysisResult` | دالة |
| `كريكيت_كلينت_أنواع_بريك_كوت` | `cricket_client.types.PriceQuote` | دالة |
| `كريكيت_كلينت_أنواع_تشيرب_تشانيل` | `cricket_client.types.ChirpChannel` | دالة |
| `كريكيت_كلينت_أنواع_تشيرب_ريكورد` | `cricket_client.types.ChirpRecord` | دالة |
| `كريكيت_كلينت_أنواع_تير` | `cricket_client.types.Tier` | دالة |
| `كريكيت_كلينت_أنواع_جاس_وبتيميزاتيون` | `cricket_client.types.GasOptimization` | دالة |
| `كريكيت_كلينت_أنواع_ريسك_راتينج` | `cricket_client.types.RiskRating` | دالة |
| `كريكيت_كلينت_أنواع_ريسك_سكور` | `cricket_client.types.RiskScore` | دالة |
| `كريكيت_كلينت_أنواع_ريسك_علم` | `cricket_client.types.RiskFlag` | دالة |
| `كريكيت_كلينت_أنواع_سبريد_اناليسيس` | `cricket_client.types.SpreadAnalysis` | دالة |
| `كريكيت_كلينت_أنواع_سكان_ريسبونس` | `cricket_client.types.ScanResponse` | دالة |
| `كريكيت_كلينت_أنواع_سكان_نتيجة` | `cricket_client.types.ScanResult` | دالة |
| `كريكيت_كلينت_أنواع_سلسلة` | `cricket_client.types.Chain` | دالة |
| `كريكيت_كلينت_أنواع_سوجيستيد_فيكس` | `cricket_client.types.SuggestedFix` | دالة |
| `كريكيت_كلينت_أنواع_سيجنال` | `cricket_client.types.Signal` | دالة |
| `كريكيت_كلينت_أنواع_سيجنال_سترينجث` | `cricket_client.types.SignalStrength` | دالة |
| `كريكيت_كلينت_أنواع_سيجنال_نوع` | `cricket_client.types.SignalType` | دالة |
| `كريكيت_كلينت_أنواع_سيجنال_يفيدينك` | `cricket_client.types.SignalEvidence` | دالة |
| `كريكيت_كلينت_أنواع_سيفيريتي` | `cricket_client.types.Severity` | دالة |
| `كريكيت_كلينت_أنواع_فيندينج` | `cricket_client.types.Finding` | دالة |
| `كريكيت_كلينت_أنواع_فينوي` | `cricket_client.types.Venue` | دالة |
| `كريكيت_كلينت_أنواع_فينوي_بريك_زوج` | `cricket_client.types.VenuePricePair` | دالة |
| `كريكيت_كلينت_أنواع_فينوي_نوع` | `cricket_client.types.VenueType` | دالة |
| `كريكيت_كلينت_أنواع_لانجواج` | `cricket_client.types.Language` | دالة |
| `كريكيت_كلينت_أنواع_واتشليست_ينتري` | `cricket_client.types.WatchlistEntry` | دالة |
| `كريكيت_كلينت_أنواع_واليت_بروفيل` | `cricket_client.types.WalletProfile` | دالة |
| `كريكيت_كلينت_أنواع_واليت_ستيل` | `cricket_client.types.WalletStyle` | دالة |
| `كريكيت_كلينت_بولس_بولس_كلينت` | `cricket_client.pulse.PulseClient` | دالة |
| `كريكيت_كلينت_بولس_بولس_كلينت_جلب_بريك` | `cricket_client.pulse.PulseClient.get_price` | دالة |
| `كريكيت_كلينت_بولس_بولس_كلينت_جلب_سبريد` | `cricket_client.pulse.PulseClient.get_spread` | دالة |
| `كريكيت_كلينت_بولس_بولس_كلينت_جلب_فينويس` | `cricket_client.pulse.PulseClient.get_venues` | دالة |
| `كريكيت_كلينت_تشيربس_تشيربس_كلينت` | `cricket_client.chirps.ChirpsClient` | دالة |
| `كريكيت_كلينت_تشيربس_تشيربس_كلينت_إنشاء_تشانيل` | `cricket_client.chirps.ChirpsClient.create_channel` | دالة |
| `كريكيت_كلينت_تشيربس_تشيربس_كلينت_احذف_تشانيل` | `cricket_client.chirps.ChirpsClient.delete_channel` | دالة |
| `كريكيت_كلينت_تشيربس_تشيربس_كلينت_تيست_تشانيل` | `cricket_client.chirps.ChirpsClient.test_channel` | دالة |
| `كريكيت_كلينت_تشيربس_تشيربس_كلينت_جلب_هيستوري` | `cricket_client.chirps.ChirpsClient.get_history` | دالة |
| `كريكيت_كلينت_تشيربس_تشيربس_كلينت_قائمة_تشانيلس` | `cricket_client.chirps.ChirpsClient.list_channels` | دالة |
| `كريكيت_كلينت_ديبوجير_ديبوجير_كلينت` | `cricket_client.debugger.DebuggerClient` | دالة |
| `كريكيت_كلينت_ديبوجير_ديبوجير_كلينت_اناليز` | `cricket_client.debugger.DebuggerClient.analyze` | دالة |
| `كريكيت_كلينت_فيريفلي_فيريفلي_كلينت` | `cricket_client.firefly.FireflyClient` | دالة |
| `كريكيت_كلينت_فيريفلي_فيريفلي_كلينت_تراك` | `cricket_client.firefly.FireflyClient.track` | دالة |
| `كريكيت_كلينت_فيريفلي_فيريفلي_كلينت_جلب_سيجنالس` | `cricket_client.firefly.FireflyClient.get_signals` | دالة |
| `كريكيت_كلينت_فيريفلي_فيريفلي_كلينت_جلب_ليديربورد` | `cricket_client.firefly.FireflyClient.get_leaderboard` | دالة |
| `كريكيت_كلينت_فيريفلي_فيريفلي_كلينت_جلب_واليت` | `cricket_client.firefly.FireflyClient.get_wallet` | دالة |
| `كريكيت_كلينت_كلينت_كريكيت_إعداد` | `cricket_client.client.CricketConfig` | دالة |
| `كريكيت_كلينت_كلينت_كريكيت_كلينت` | `cricket_client.client.CricketClient` | دالة |
| `كريكيت_كلينت_كلينت_كريكيت_كلينت_أغلق` | `cricket_client.client.CricketClient.close` | دالة |
| `كريكيت_كلينت_مانتيس_مانتيس_كلينت` | `cricket_client.mantis.MantisClient` | دالة |
| `كريكيت_كلينت_مانتيس_مانتيس_كلينت_أضف_إلى_واتشليست` | `cricket_client.mantis.MantisClient.add_to_watchlist` | دالة |
| `كريكيت_كلينت_مانتيس_مانتيس_كلينت_جلب_سكور` | `cricket_client.mantis.MantisClient.get_score` | دالة |
| `كريكيت_كلينت_مانتيس_مانتيس_كلينت_جلب_واتشليست` | `cricket_client.mantis.MantisClient.get_watchlist` | دالة |
| `كريكيت_كلينت_مانتيس_مانتيس_كلينت_سكان` | `cricket_client.mantis.MantisClient.scan` | دالة |
| `كريكيت_كلينت_هتب_هتب_كلينت` | `cricket_client.http.HttpClient` | دالة |
| `كريكيت_كلينت_هتب_هتب_كلينت_أغلق` | `cricket_client.http.HttpClient.close` | دالة |
| `كريكيت_كلينت_هتب_هتب_كلينت_احذف` | `cricket_client.http.HttpClient.delete` | دالة |
| `كريكيت_كلينت_هتب_هتب_كلينت_بوست` | `cricket_client.http.HttpClient.post` | دالة |
| `كريكيت_كلينت_هتب_هتب_كلينت_جلب` | `cricket_client.http.HttpClient.get` | دالة |
| `كريكيت_كلينت_يكسيبتيونس_كريكيت_خطأ` | `cricket_client.exceptions.CricketError` | دالة |
| `كريكيت_كلينت_أنواع_تير_APEX` | `cricket_client.types.Tier.APEX` | ثابت |
| `كريكيت_كلينت_أنواع_تير_SCOUT` | `cricket_client.types.Tier.SCOUT` | ثابت |
| `كريكيت_كلينت_أنواع_تير_كولوني` | `cricket_client.types.Tier.COLONY` | ثابت |
| `كريكيت_كلينت_أنواع_تير_هونتير` | `cricket_client.types.Tier.HUNTER` | ثابت |
| `كريكيت_كلينت_أنواع_ريسك_راتينج_HIGH` | `cricket_client.types.RiskRating.HIGH` | ثابت |
| `كريكيت_كلينت_أنواع_ريسك_راتينج_LOW` | `cricket_client.types.RiskRating.LOW` | ثابت |
| `كريكيت_كلينت_أنواع_ريسك_راتينج_كريتيكال` | `cricket_client.types.RiskRating.CRITICAL` | ثابت |
| `كريكيت_كلينت_أنواع_ريسك_راتينج_موديرات` | `cricket_client.types.RiskRating.MODERATE` | ثابت |
| `كريكيت_كلينت_أنواع_سلسلة_BASE` | `cricket_client.types.Chain.BASE` | ثابت |
| `كريكيت_كلينت_أنواع_سلسلة_اربيتروم` | `cricket_client.types.Chain.ARBITRUM` | ثابت |
| `كريكيت_كلينت_أنواع_سلسلة_سولانا` | `cricket_client.types.Chain.SOLANA` | ثابت |
| `كريكيت_كلينت_أنواع_سلسلة_يثيريوم` | `cricket_client.types.Chain.ETHEREUM` | ثابت |
| `كريكيت_كلينت_أنواع_سيجنال_سترينجث_WEAK` | `cricket_client.types.SignalStrength.WEAK` | ثابت |
| `كريكيت_كلينت_أنواع_سيجنال_سترينجث_سترونج` | `cricket_client.types.SignalStrength.STRONG` | ثابت |
| `كريكيت_كلينت_أنواع_سيجنال_سترينجث_موديرات` | `cricket_client.types.SignalStrength.MODERATE` | ثابت |
| `كريكيت_كلينت_أنواع_سيجنال_نوع_اكومولاتيون` | `cricket_client.types.SignalType.ACCUMULATION` | ثابت |
| `كريكيت_كلينت_أنواع_سيجنال_نوع_ديفيرجينك` | `cricket_client.types.SignalType.DIVERGENCE` | ثابت |
| `كريكيت_كلينت_أنواع_سيجنال_نوع_يكسودوس` | `cricket_client.types.SignalType.EXODUS` | ثابت |
| `كريكيت_كلينت_أنواع_سيفيريتي_HIGH` | `cricket_client.types.Severity.HIGH` | ثابت |
| `كريكيت_كلينت_أنواع_سيفيريتي_LOW` | `cricket_client.types.Severity.LOW` | ثابت |
| `كريكيت_كلينت_أنواع_سيفيريتي_كريتيكال` | `cricket_client.types.Severity.CRITICAL` | ثابت |
| `كريكيت_كلينت_أنواع_سيفيريتي_ميديوم` | `cricket_client.types.Severity.MEDIUM` | ثابت |
| `كريكيت_كلينت_أنواع_فينوي_نوع_CEX` | `cricket_client.types.VenueType.CEX` | ثابت |
| `كريكيت_كلينت_أنواع_فينوي_نوع_DEX` | `cricket_client.types.VenueType.DEX` | ثابت |
| `كريكيت_كلينت_أنواع_لانجواج_RUST` | `cricket_client.types.Language.RUST` | ثابت |
| `كريكيت_كلينت_أنواع_لانجواج_VYPER` | `cricket_client.types.Language.VYPER` | ثابت |
| `كريكيت_كلينت_أنواع_لانجواج_سوليديتي` | `cricket_client.types.Language.SOLIDITY` | ثابت |
| `كريكيت_كلينت_أنواع_واليت_ستيل_EARLY_اكومولاتور` | `cricket_client.types.WalletStyle.EARLY_ACCUMULATOR` | ثابت |
| `كريكيت_كلينت_أنواع_واليت_ستيل_SMART_كونتراكت_ديبلوير` | `cricket_client.types.WalletStyle.SMART_CONTRACT_DEPLOYER` | ثابت |
| `كريكيت_كلينت_أنواع_واليت_ستيل_WHALE_MOVER` | `cricket_client.types.WalletStyle.WHALE_MOVER` | ثابت |
| `كريكيت_كلينت_أنواع_واليت_ستيل_سنيبير` | `cricket_client.types.WalletStyle.SNIPER` | ثابت |
| `كريكيت_كلينت_أنواع_واليت_ستيل_مومينتوم_ترادير` | `cricket_client.types.WalletStyle.MOMENTUM_TRADER` | ثابت |
| `كريكيت_كلينت_أنواع_واليت_ستيل_ونكنون` | `cricket_client.types.WalletStyle.UNKNOWN` | ثابت |
