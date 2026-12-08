"""مولّد تلقائياً — مكتبة cricket_client لـ APL.

مكتبة cricket_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cricket_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRICKET_CLIENT_FUNCS = {
    "كريكيت_كلينت_أنواع_اناليسيس_نتيجة": "cricket_client.types.AnalysisResult",
    "كريكيت_كلينت_أنواع_بريك_كوت": "cricket_client.types.PriceQuote",
    "كريكيت_كلينت_أنواع_تشيرب_تشانيل": "cricket_client.types.ChirpChannel",
    "كريكيت_كلينت_أنواع_تشيرب_ريكورد": "cricket_client.types.ChirpRecord",
    "كريكيت_كلينت_أنواع_تير": "cricket_client.types.Tier",
    "كريكيت_كلينت_أنواع_جاس_وبتيميزاتيون": "cricket_client.types.GasOptimization",
    "كريكيت_كلينت_أنواع_ريسك_راتينج": "cricket_client.types.RiskRating",
    "كريكيت_كلينت_أنواع_ريسك_سكور": "cricket_client.types.RiskScore",
    "كريكيت_كلينت_أنواع_ريسك_علم": "cricket_client.types.RiskFlag",
    "كريكيت_كلينت_أنواع_سبريد_اناليسيس": "cricket_client.types.SpreadAnalysis",
    "كريكيت_كلينت_أنواع_سكان_ريسبونس": "cricket_client.types.ScanResponse",
    "كريكيت_كلينت_أنواع_سكان_نتيجة": "cricket_client.types.ScanResult",
    "كريكيت_كلينت_أنواع_سلسلة": "cricket_client.types.Chain",
    "كريكيت_كلينت_أنواع_سوجيستيد_فيكس": "cricket_client.types.SuggestedFix",
    "كريكيت_كلينت_أنواع_سيجنال": "cricket_client.types.Signal",
    "كريكيت_كلينت_أنواع_سيجنال_سترينجث": "cricket_client.types.SignalStrength",
    "كريكيت_كلينت_أنواع_سيجنال_نوع": "cricket_client.types.SignalType",
    "كريكيت_كلينت_أنواع_سيجنال_يفيدينك": "cricket_client.types.SignalEvidence",
    "كريكيت_كلينت_أنواع_سيفيريتي": "cricket_client.types.Severity",
    "كريكيت_كلينت_أنواع_فيندينج": "cricket_client.types.Finding",
    "كريكيت_كلينت_أنواع_فينوي": "cricket_client.types.Venue",
    "كريكيت_كلينت_أنواع_فينوي_بريك_زوج": "cricket_client.types.VenuePricePair",
    "كريكيت_كلينت_أنواع_فينوي_نوع": "cricket_client.types.VenueType",
    "كريكيت_كلينت_أنواع_لانجواج": "cricket_client.types.Language",
    "كريكيت_كلينت_أنواع_واتشليست_ينتري": "cricket_client.types.WatchlistEntry",
    "كريكيت_كلينت_أنواع_واليت_بروفيل": "cricket_client.types.WalletProfile",
    "كريكيت_كلينت_أنواع_واليت_ستيل": "cricket_client.types.WalletStyle",
    "كريكيت_كلينت_بولس_بولس_كلينت": "cricket_client.pulse.PulseClient",
    "كريكيت_كلينت_بولس_بولس_كلينت_جلب_بريك": "cricket_client.pulse.PulseClient.get_price",
    "كريكيت_كلينت_بولس_بولس_كلينت_جلب_سبريد": "cricket_client.pulse.PulseClient.get_spread",
    "كريكيت_كلينت_بولس_بولس_كلينت_جلب_فينويس": "cricket_client.pulse.PulseClient.get_venues",
    "كريكيت_كلينت_تشيربس_تشيربس_كلينت": "cricket_client.chirps.ChirpsClient",
    "كريكيت_كلينت_تشيربس_تشيربس_كلينت_إنشاء_تشانيل": "cricket_client.chirps.ChirpsClient.create_channel",
    "كريكيت_كلينت_تشيربس_تشيربس_كلينت_احذف_تشانيل": "cricket_client.chirps.ChirpsClient.delete_channel",
    "كريكيت_كلينت_تشيربس_تشيربس_كلينت_تيست_تشانيل": "cricket_client.chirps.ChirpsClient.test_channel",
    "كريكيت_كلينت_تشيربس_تشيربس_كلينت_جلب_هيستوري": "cricket_client.chirps.ChirpsClient.get_history",
    "كريكيت_كلينت_تشيربس_تشيربس_كلينت_قائمة_تشانيلس": "cricket_client.chirps.ChirpsClient.list_channels",
    "كريكيت_كلينت_ديبوجير_ديبوجير_كلينت": "cricket_client.debugger.DebuggerClient",
    "كريكيت_كلينت_ديبوجير_ديبوجير_كلينت_اناليز": "cricket_client.debugger.DebuggerClient.analyze",
    "كريكيت_كلينت_فيريفلي_فيريفلي_كلينت": "cricket_client.firefly.FireflyClient",
    "كريكيت_كلينت_فيريفلي_فيريفلي_كلينت_تراك": "cricket_client.firefly.FireflyClient.track",
    "كريكيت_كلينت_فيريفلي_فيريفلي_كلينت_جلب_سيجنالس": "cricket_client.firefly.FireflyClient.get_signals",
    "كريكيت_كلينت_فيريفلي_فيريفلي_كلينت_جلب_ليديربورد": "cricket_client.firefly.FireflyClient.get_leaderboard",
    "كريكيت_كلينت_فيريفلي_فيريفلي_كلينت_جلب_واليت": "cricket_client.firefly.FireflyClient.get_wallet",
    "كريكيت_كلينت_كلينت_كريكيت_إعداد": "cricket_client.client.CricketConfig",
    "كريكيت_كلينت_كلينت_كريكيت_كلينت": "cricket_client.client.CricketClient",
    "كريكيت_كلينت_كلينت_كريكيت_كلينت_أغلق": "cricket_client.client.CricketClient.close",
    "كريكيت_كلينت_مانتيس_مانتيس_كلينت": "cricket_client.mantis.MantisClient",
    "كريكيت_كلينت_مانتيس_مانتيس_كلينت_أضف_إلى_واتشليست": "cricket_client.mantis.MantisClient.add_to_watchlist",
    "كريكيت_كلينت_مانتيس_مانتيس_كلينت_جلب_سكور": "cricket_client.mantis.MantisClient.get_score",
    "كريكيت_كلينت_مانتيس_مانتيس_كلينت_جلب_واتشليست": "cricket_client.mantis.MantisClient.get_watchlist",
    "كريكيت_كلينت_مانتيس_مانتيس_كلينت_سكان": "cricket_client.mantis.MantisClient.scan",
    "كريكيت_كلينت_هتب_هتب_كلينت": "cricket_client.http.HttpClient",
    "كريكيت_كلينت_هتب_هتب_كلينت_أغلق": "cricket_client.http.HttpClient.close",
    "كريكيت_كلينت_هتب_هتب_كلينت_احذف": "cricket_client.http.HttpClient.delete",
    "كريكيت_كلينت_هتب_هتب_كلينت_بوست": "cricket_client.http.HttpClient.post",
    "كريكيت_كلينت_هتب_هتب_كلينت_جلب": "cricket_client.http.HttpClient.get",
    "كريكيت_كلينت_يكسيبتيونس_كريكيت_خطأ": "cricket_client.exceptions.CricketError",
}

CRICKET_CLIENT_CONSTS = {
    "كريكيت_كلينت_أنواع_تير_APEX": "cricket_client.types.Tier.APEX",
    "كريكيت_كلينت_أنواع_تير_SCOUT": "cricket_client.types.Tier.SCOUT",
    "كريكيت_كلينت_أنواع_تير_كولوني": "cricket_client.types.Tier.COLONY",
    "كريكيت_كلينت_أنواع_تير_هونتير": "cricket_client.types.Tier.HUNTER",
    "كريكيت_كلينت_أنواع_ريسك_راتينج_HIGH": "cricket_client.types.RiskRating.HIGH",
    "كريكيت_كلينت_أنواع_ريسك_راتينج_LOW": "cricket_client.types.RiskRating.LOW",
    "كريكيت_كلينت_أنواع_ريسك_راتينج_كريتيكال": "cricket_client.types.RiskRating.CRITICAL",
    "كريكيت_كلينت_أنواع_ريسك_راتينج_موديرات": "cricket_client.types.RiskRating.MODERATE",
    "كريكيت_كلينت_أنواع_سلسلة_BASE": "cricket_client.types.Chain.BASE",
    "كريكيت_كلينت_أنواع_سلسلة_اربيتروم": "cricket_client.types.Chain.ARBITRUM",
    "كريكيت_كلينت_أنواع_سلسلة_سولانا": "cricket_client.types.Chain.SOLANA",
    "كريكيت_كلينت_أنواع_سلسلة_يثيريوم": "cricket_client.types.Chain.ETHEREUM",
    "كريكيت_كلينت_أنواع_سيجنال_سترينجث_WEAK": "cricket_client.types.SignalStrength.WEAK",
    "كريكيت_كلينت_أنواع_سيجنال_سترينجث_سترونج": "cricket_client.types.SignalStrength.STRONG",
    "كريكيت_كلينت_أنواع_سيجنال_سترينجث_موديرات": "cricket_client.types.SignalStrength.MODERATE",
    "كريكيت_كلينت_أنواع_سيجنال_نوع_اكومولاتيون": "cricket_client.types.SignalType.ACCUMULATION",
    "كريكيت_كلينت_أنواع_سيجنال_نوع_ديفيرجينك": "cricket_client.types.SignalType.DIVERGENCE",
    "كريكيت_كلينت_أنواع_سيجنال_نوع_يكسودوس": "cricket_client.types.SignalType.EXODUS",
    "كريكيت_كلينت_أنواع_سيفيريتي_HIGH": "cricket_client.types.Severity.HIGH",
    "كريكيت_كلينت_أنواع_سيفيريتي_LOW": "cricket_client.types.Severity.LOW",
    "كريكيت_كلينت_أنواع_سيفيريتي_كريتيكال": "cricket_client.types.Severity.CRITICAL",
    "كريكيت_كلينت_أنواع_سيفيريتي_ميديوم": "cricket_client.types.Severity.MEDIUM",
    "كريكيت_كلينت_أنواع_فينوي_نوع_CEX": "cricket_client.types.VenueType.CEX",
    "كريكيت_كلينت_أنواع_فينوي_نوع_DEX": "cricket_client.types.VenueType.DEX",
    "كريكيت_كلينت_أنواع_لانجواج_RUST": "cricket_client.types.Language.RUST",
    "كريكيت_كلينت_أنواع_لانجواج_VYPER": "cricket_client.types.Language.VYPER",
    "كريكيت_كلينت_أنواع_لانجواج_سوليديتي": "cricket_client.types.Language.SOLIDITY",
    "كريكيت_كلينت_أنواع_واليت_ستيل_EARLY_اكومولاتور": "cricket_client.types.WalletStyle.EARLY_ACCUMULATOR",
    "كريكيت_كلينت_أنواع_واليت_ستيل_SMART_كونتراكت_ديبلوير": "cricket_client.types.WalletStyle.SMART_CONTRACT_DEPLOYER",
    "كريكيت_كلينت_أنواع_واليت_ستيل_WHALE_MOVER": "cricket_client.types.WalletStyle.WHALE_MOVER",
    "كريكيت_كلينت_أنواع_واليت_ستيل_سنيبير": "cricket_client.types.WalletStyle.SNIPER",
    "كريكيت_كلينت_أنواع_واليت_ستيل_مومينتوم_ترادير": "cricket_client.types.WalletStyle.MOMENTUM_TRADER",
    "كريكيت_كلينت_أنواع_واليت_ستيل_ونكنون": "cricket_client.types.WalletStyle.UNKNOWN",
}

IMPORT_MODULES = ['cricket_client', 'cricket_client.chirps', 'cricket_client.client', 'cricket_client.debugger', 'cricket_client.exceptions', 'cricket_client.firefly', 'cricket_client.http', 'cricket_client.mantis', 'cricket_client.pulse', 'cricket_client.types']
IMPORT_CHECK = r"(?<![\w.])(?:cricket_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRICKET_CLIENT_HELP = [
    "# cricket_client - مكتبة cricket_client للغة APL",
]

_CRICKET_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cricket_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRICKET_CLIENT_CONSTS:
        return CRICKET_CLIENT_CONSTS[word]
    if word in CRICKET_CLIENT_FUNCS:
        return CRICKET_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRICKET_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRICKET_CLIENT_TOKEN.sub(_cricket_client_replace, text)
