"""Content bank for the gold/forex trading niche (English only).

Everything here is plain data: hooks, tips, hashtags, CTAs. main.py and
caption_builder.py pick from these lists so every post is a fresh
combination instead of a repeated template. Edit these lists freely to
match your voice -- no code changes needed elsewhere.
"""

# Search terms used against the Pexels API. Keep these visual and generic;
# Pexels has no literal "gold trading" footage, so we mix finance-adjacent
# and gold-adjacent scenes that read well with a text overlay.
STOCK_SEARCH_TERMS = [
    "gold bars",
    "stock market chart",
    "trading desk",
    "forex chart screen",
    "candlestick chart",
    "financial graph",
    "business chart growth",
    "money currency",
    "stock exchange",
    "investment finance",
]

# Short, punchy hooks -- the first line of the caption / on-video text.
# This is what stops the scroll, so keep each under ~60 characters.
HOOKS = [
    "Gold doesn't lie. Your strategy might.",
    "3 seconds to check gold before you trade it.",
    "The one gold setup most traders miss.",
    "Why XAU/USD keeps humbling traders this week.",
    "Gold is telling a story. Are you reading it?",
    "This is the level gold traders are watching.",
    "Stop guessing gold's next move.",
    "Every pip on gold has a reason. Here's one.",
    "The market moved. Did your plan?",
    "Read this before your next gold trade.",
    "Most gold traders lose to their own hesitation, not the market.",
    "Here's what separates a plan from a hope.",
    "Gold rewards patience more than it rewards speed.",
    "The chart already told you. Did you listen?",
    "A clean setup doesn't need a loud caption.",
    "What's your biggest lesson from a losing trade?",
]

# Educational / value-add tips. These are intentionally generic market
# education, not personalized financial advice or return promises.
TIPS = [
    "Gold tends to react sharply around US CPI and NFP releases -- mark your calendar.",
    "A strong US Dollar Index (DXY) usually pressures gold lower, and vice versa.",
    "Round numbers like $2,000 or $2,300 often act as psychological support/resistance on XAU/USD.",
    "Risk management beats prediction: define your stop-loss before you enter, not after.",
    "Gold often moves inversely to real yields -- worth watching alongside the price chart.",
    "Overtrading during low-volume Asian sessions is a common gold-trading mistake.",
    "A trading journal turns random trades into a repeatable process.",
    "Volatility spikes around FOMC meetings -- position size accordingly.",
    "Support and resistance are zones, not exact lines. Give trades room to breathe.",
    "The best setup is worthless without the discipline to follow your own rules.",
    "Gold's daily range compresses before major news -- a quiet chart isn't a dead chart.",
    "Correlation isn't causation, but DXY, yields, and gold rarely move in isolation.",
    "A missed trade costs you nothing. A bad trade can cost you weeks.",
    "Backtesting a setup once isn't validation -- consistency over time is.",
]

# Calls-to-action promoting the trading bot (sold as a 6-month or 1-year
# subscription via the Telegram channel linked in bio, or by DM). Kept
# factual (no "guaranteed profit" / "get rich" language) to stay within
# Instagram's ad policy norms and basic advertising-honesty practice.
CTAS = [
    "Want your gold trades executed with zero emotion? Join the Telegram channel in my bio -- 6-month & 1-year access available.",
    "I trade with my own automated expert on gold. Get it via the Telegram in bio, or just DM me.",
    "Tired of watching charts all day? My bot does it for you. Telegram channel in bio for subscription options.",
    "Automate your gold strategy the way I do -- Telegram link in bio, or DM me for details.",
    "Consistency beats emotion. That's why I trade with my own bot -- 6-month & 1-year plans open, link in bio.",
    "Every signal I post, my own bot executes -- no manual clicks, no hesitation. Link in bio.",
    "Works with your broker or prop firm, you just set the lot size. Message us to get started.",
    "A ready XAUUSD preset, tested and optimized -- 6-month or 1-year license, full support included.",
    "Stop watching charts all day. Let the bot trade the plan while you live your life. Link in bio.",
    "Same signals, zero delay, zero emotion -- that's what automation buys you. DM for details.",
    "No fear, no greed -- just logic. Every entry and exit calculated before the trade, not during it. Link in bio.",
    "Precise entry, precise exit, zero emotion -- that's the whole edge. Telegram in bio for access.",
]

# Mandatory risk disclaimer appended to every caption. Do not remove --
# trading content without a risk disclosure is misleading and can violate
# advertising standards in many jurisdictions.
DISCLAIMER = (
    "⚠️ Educational content only, not financial advice. "
    "Trading gold/forex carries a high level of risk and may not be suitable for everyone. "
    "Past performance does not guarantee future results."
)

# Hashtags, focused on gold / signals / trading (account owner's request,
# 2026-10-26, to get the content discovered). Every caption carries
# BRAND_HASHTAGS + the CORE set for its language, then a rotating subset of
# that language's pool tops it up to caption_builder.MAX_HASHTAGS --
# rotation so the exact same block doesn't repeat every day (reads as spam
# and can suppress reach). Persian-day posts mix in a few English core tags
# too, since #xauusd / #goldsignals are searched in every language.
CORE_HASHTAGS = {
    "en": ["#gold", "#xauusd", "#goldsignals", "#goldtrading", "#tradingsignals",
           "#forexsignals", "#trading", "#forex"],
    "fa": ["#طلا", "#سیگنال_طلا", "#سیگنال", "#ترید", "#فارکس", "#انس_جهانی",
           "#xauusd", "#goldsignals", "#tradingsignals"],
}

HASHTAGS = [
    "#goldprice", "#goldanalysis", "#goldforecast", "#xauusdsignals", "#xauusdanalysis",
    "#signals", "#freesignals", "#forextrading", "#forextrader", "#forexmarket",
    "#forexlife", "#trader", "#tradinglife", "#daytrading", "#swingtrading",
    "#scalping", "#priceaction", "#technicalanalysis", "#tradingstrategy",
    "#tradereducation", "#tradertips", "#riskmanagement", "#tradingbot",
    "#algotrading", "#automatedtrading", "#mt5", "#metatrader5", "#propfirm",
    "#fundedtrader", "#preciousmetals",
]

HASHTAGS_FA = [
    "#سیگنال_فارکس", "#سیگنال_رایگان", "#سیگنال_ترید", "#اونس_طلا", "#بازار_طلا",
    "#تحلیل_طلا", "#قیمت_طلا", "#تریدر", "#معامله_گر", "#معامله_گری", "#آموزش_ترید",
    "#آموزش_فارکس", "#تحلیل_تکنیکال", "#پرایس_اکشن", "#مدیریت_سرمایه",
    "#مدیریت_ریسک", "#ربات_معامله_گر", "#متاتریدر", "#پراپ_فرم", "#پراپ_تریدینگ",
    "#بازار_جهانی", "#کسب_درآمد_دلاری", "#اسکلپ", "#goldtrading", "#forexsignals",
    "#forex", "#trading", "#priceaction",
]

# Branded/always-on tags -- identity hashtags kept in every post regardless
# of rotation.
BRAND_HASHTAGS = ["#goldhamedsignals"]

# Auto-reply templates for comments on our own posts (reply_comments.py).
# "{name}" is filled with the commenter's Instagram username. Language is
# picked per-comment by detecting Persian/Arabic script in their comment
# text (see comment_autoresponder.py) -- these invite them to the free
# Telegram channel, not the paid bot, so they stay a soft, honest CTA.
COMMENT_REPLIES_EN = [
    "Hey {name}, thanks for stopping by! \U0001F64C We share free XAUUSD signals & daily analysis in our Telegram channel -- link in bio, come join us!",
    "Appreciate you, {name}! \U0001F64F Free gold signals + daily breakdowns are waiting for you in our Telegram -- link in bio.",
    "Thanks for the love, {name}! Join our free Telegram channel (link in bio) for daily XAUUSD signals and analysis.",
]

COMMENT_REPLIES_FA = [
    "سلام {name} عزیز، ممنون که وقت گذاشتی \U0001F64C سیگنال‌های رایگان طلا و تحلیل روزانه رو تو کانال تلگرام‌مون داریم -- لینک تو بایو، بیا عضو شو!",
    "دستت درد نکنه {name}! \U0001F64F سیگنال رایگان طلا + تحلیل هر روز منتظرته تو تلگرام -- لینک تو بایو.",
    "ممنون از همراهیت {name}! کانال تلگرام رایگان‌مون رو از لینک تو بایو ببین، هر روز سیگنال XAUUSD می‌ذاریم.",
]

# The channel's actual Telegram invite link. Comments (like captions) never
# render links as tappable on Instagram -- only the bio link does -- but
# spelling it out here still lets people copy it straight from the post,
# which is what FIRST_COMMENT_EN/FA below are for.
TELEGRAM_CHANNEL_URL = "https://t.me/+L8xT0WpBnJtjZjA0"

# Auto-posted as the very first comment on every new Reel/feed post/carousel
# (main.py run_publish(), via instagram_publish.create_comment) -- an
# evergreen CTA with the channel link spelled out for easy copy-paste, not
# rotated since there's nothing to keep fresh about a fixed link.
FIRST_COMMENT_EN = f"\U0001F517 Free daily XAUUSD signals in our Telegram channel: {TELEGRAM_CHANNEL_URL}"
FIRST_COMMENT_FA = f"\U0001F517 سیگنال‌های رایگان روزانه‌ی طلا تو کانال تلگرام‌مون: {TELEGRAM_CHANNEL_URL}"

# Story cards are read in ~2 seconds each, so lines stay short -- but a
# whole day's STORIES_PER_DAY slides come from ONE set here, not random
# picks off a flat list, so the sequence reads as one connected thread
# (a shared "topic" kicker + a build-up) instead of disconnected one-liners.
# Each set must have exactly STORIES_PER_DAY (see main.py) lines.
STORY_SETS = [
    {
        "topic": "RISK FIRST",
        "lines": [
            "Before you enter, know your exit.",
            "Risk 1%, not your whole week.",
            "Your stop-loss is not optional.",
            "Protect your capital first. Grow it second.",
            "A small profit beats a big loss.",
        ],
    },
    {
        "topic": "AFTER A LOSS",
        "lines": [
            "You just took a loss. Don't rush back in.",
            "Close the chart. Breathe. Reset.",
            "One loss is data, not a verdict.",
            "Review the trade, not your worth.",
            "Come back only when your plan is clear again.",
        ],
    },
    {
        "topic": "WHY WE AUTOMATE",
        "lines": [
            "Every signal we post, our bot executes.",
            "No manual clicks. No hesitation.",
            "Runs on MT5, on your PC -- not your phone.",
            "Works with any broker, any prop firm.",
            "6-month or 1-year license. Telegram in bio.",
        ],
    },
    {
        "topic": "PATIENCE PAYS",
        "lines": [
            "Gold rewards patience more than speed.",
            "The best trade is sometimes no trade.",
            "One good setup beats ten random trades.",
            "Boredom is not a reason to enter.",
            "Discipline works from anywhere -- a desk or a beach.",
        ],
    },
    {
        "topic": "READ THE CHART",
        "lines": [
            "Price action is the only truth.",
            "Support and resistance are zones, not lines.",
            "A quiet chart isn't a dead chart.",
            "Volatility spikes around big news -- size down.",
            "The chart already told you. Did you listen?",
        ],
    },
    {
        "topic": "EMOTIONS COST MONEY",
        "lines": [
            "Fear closes winners early.",
            "Greed holds losers too long.",
            "Emotions are the real spread cost.",
            "No emotion. Just logic and precision.",
            "That's why our bot trades it, not us.",
        ],
    },
    {
        "topic": "KNOW THE LEVELS",
        "lines": [
            "Round numbers like $2,000 act like magnets.",
            "DXY up, gold down. Usually.",
            "CPI and NFP days move gold hard.",
            "Real yields and gold rarely move alone.",
            "Know the calendar before you know the entry.",
        ],
    },
    {
        "topic": "PRECISE ENTRY, PRECISE EXIT",
        "lines": [
            "Every entry, every exit -- calculated, not guessed.",
            "No fear, no greed -- just logic.",
            "Pre-calculated levels. Zero manual clicks.",
            "Signal in. Trade out. Same process, every time.",
            "That's what automation buys you. Link in bio.",
        ],
    },
    {
        # Five real, sourced facts (account owner reviewed and picked
        # these from a larger researched list) instead of the usual
        # aphorisms -- BIS Triennial FX Survey 2025, ESMA 2025 retail-loss
        # data across 20 EU brokers, and gold's Jan 2026 record close
        # (sources clustered $5,405-5,602; using the rounded, safely
        # understated $5,600 rather than any single exact figure).
        "topic": "TRADE FACTS",
        "lines": [
            "$9.5 trillion moves through forex -- every single day.",
            "And yet 74-89% of retail traders still lose money in it.",
            "After 5 years, only 5-7% of traders are still profitable.",
            "Lose half your account, and the rest is usually gone within 90 days.",
            "Jan 2026: gold broke $5,600 for the first time in history.",
        ],
    },
    # Ten trading-principles/methodology topics, added at the account
    # owner's request after the original 9 sets started feeling repetitive.
    # Rotate once each before new topics get added again (see
    # story_set_cursor / story_set_fa_cursor in state.json).
    {
        "topic": "RISK:REWARD RATIO",
        "lines": [
            "Win rate doesn't matter as much as you think.",
            "A 40% win rate can still be profitable.",
            "What matters is your risk-to-reward ratio.",
            "Risk $1 to make $2 or more, every time.",
            "Do the math before the trade, not after.",
        ],
    },
    {
        "topic": "POSITION SIZING",
        "lines": [
            "Lot size isn't a feeling. It's a calculation.",
            "Risk a fixed % of your account, not a fixed lot.",
            "A $10k account and a $1k account need different sizes.",
            "Your stop-loss distance decides your position size.",
            "Same risk, every trade -- that's the goal.",
        ],
    },
    {
        "topic": "MULTI-TIMEFRAME ANALYSIS",
        "lines": [
            "The daily chart shows the story. The hourly shows the sentence.",
            "Trade with the higher timeframe trend.",
            "Use the lower timeframe only for your entry.",
            "Fighting the bigger trend is fighting the tide.",
            "Zoom out before you zoom in.",
        ],
    },
    {
        "topic": "TRADING AS A BUSINESS",
        "lines": [
            "A business has a plan. So should your trading.",
            "Track your numbers like a business tracks revenue.",
            "Rules first. Instincts second.",
            "No business survives without managing its losses.",
            "Treat it like a business, not a lottery ticket.",
        ],
    },
    {
        "topic": "DRAWDOWN MANAGEMENT",
        "lines": [
            "Every trader has losing streaks. Even the good ones.",
            "Cut your size when the losses pile up.",
            "A drawdown is a signal to slow down, not speed up.",
            "Protect what's left before you chase what's lost.",
            "Recovery starts with smaller risk, not bigger bets.",
        ],
    },
    {
        "topic": "TREND VS RANGE",
        "lines": [
            "Not every strategy works in every market.",
            "Trends reward patience. Ranges reward precision.",
            "Breakout strategies struggle in a sideways market.",
            "Know which one you're in before you enter.",
            "The chart tells you. Read it first.",
        ],
    },
    {
        "topic": "FOMO",
        "lines": [
            "The candle already moved. You didn't miss much.",
            "Chasing price is how late entries turn into early losses.",
            "If you missed the move, there's always another one.",
            "FOMO has no stop-loss.",
            "Wait for your setup, not the crowd's.",
        ],
    },
    {
        "topic": "LEVERAGE",
        "lines": [
            "Leverage doesn't create an edge. It multiplies the one you already have.",
            "The same leverage that doubles your win doubles your loss.",
            "High leverage, low size -- or it adds up fast.",
            "Leverage is a tool, not a shortcut.",
            "Respect it, or it won't respect you.",
        ],
    },
    {
        "topic": "SESSIONS & LIQUIDITY",
        "lines": [
            "Not all hours are equal for gold.",
            "London and New York overlap brings the real volume.",
            "Asian session often just drifts sideways.",
            "Thin liquidity means wider spreads and fake moves.",
            "Trade when the market is actually trading.",
        ],
    },
    {
        "topic": "BACKTEST FIRST",
        "lines": [
            "Test the idea before you trust it with real money.",
            "History doesn't repeat, but setups often do.",
            "A backtested edge beats a gut feeling.",
            "If it doesn't work on old charts, it won't work tomorrow.",
            "Prove it on paper before you prove it with capital.",
        ],
    },
    # Second batch of ten trading-principles topics, added once the first
    # batch above completed a full rotation (see story_set_cursor /
    # story_set_fa_cursor in state.json) -- account owner approved this
    # exact list before it went in.
    {
        "topic": "ORDER TYPES",
        "lines": [
            "A market order fills now, at whatever price is available.",
            "A limit order only fills at your price, or better.",
            "A stop order triggers once price reaches a level you set.",
            "Most costly mistakes come from using the wrong one at the wrong time.",
            "Know all three before you place your next trade.",
        ],
    },
    {
        "topic": "CORRELATION",
        "lines": [
            "Gold rarely moves alone.",
            "A stronger dollar usually pulls gold down, and vice versa.",
            "Real yields often move opposite to gold's price.",
            "Watch DXY and yields alongside your gold chart, not instead of it.",
            "Correlation isn't causation, but ignoring it is a mistake.",
        ],
    },
    {
        "topic": "NEWS TRADING",
        "lines": [
            "NFP, CPI, and FOMC can move gold 1% in a minute.",
            "Spreads widen and slippage spikes right before release.",
            "Many pros simply step aside during high-impact news.",
            "If you trade through it, size down and widen your stop.",
            "A plan beats a guess every time volatility spikes.",
        ],
    },
    {
        "topic": "TRADE JOURNAL",
        "lines": [
            "The trade you don't write down, you're doomed to repeat.",
            "A journal turns random trades into a repeatable process.",
            "Log the setup, the reason, and the result -- every time.",
            "Patterns in your losses show up faster on paper than in your head.",
            "Review weekly. Adjust monthly. Improve constantly.",
        ],
    },
    {
        "topic": "EMOTIONAL DISCIPLINE",
        "lines": [
            "Revenge trading turns one loss into three.",
            "The market doesn't know you're trying to win it back.",
            "Step away after a loss before you place the next trade.",
            "Patience isn't passive -- it's the hardest skill in trading.",
            "Your plan should decide the trade, not your mood.",
        ],
    },
    {
        "topic": "SUPPORT & RESISTANCE",
        "lines": [
            "A level isn't a line -- it's a zone.",
            "Price respects areas more often than exact numbers.",
            "The more times a level holds, the more traders watch it.",
            "A broken resistance often becomes new support.",
            "Mark your zones before the session starts, not during it.",
        ],
    },
    {
        "topic": "MARKET STRUCTURE",
        "lines": [
            "Higher highs and higher lows -- that's an uptrend, simply put.",
            "A break of structure is often the first clue a trend is shifting.",
            "Trade with structure until it proves otherwise.",
            "Counter-trend trades need stronger evidence, not just a hunch.",
            "Structure tells you the story price is already writing.",
        ],
    },
    {
        "topic": "OVERTRADING",
        "lines": [
            "More trades rarely means more profit.",
            "Boredom is not a trading signal.",
            "One clean setup beats five mediocre ones.",
            "Overtrading usually shows up right after a big win or a big loss.",
            "Quality of entries matters more than quantity of trades.",
        ],
    },
    {
        "topic": "STOP LOSS PLACEMENT",
        "lines": [
            "A stop loss too tight gets you stopped out by noise.",
            "A stop loss too wide turns a small loss into a big one.",
            "Place it where your setup is wrong, not where you feel safe.",
            "Behind structure, not behind hope.",
            "Every trade needs one before it needs anything else.",
        ],
    },
    {
        "topic": "TRADING PLAN",
        "lines": [
            "A trading plan turns decisions into routines.",
            "Write your entry rules, exit rules, and risk limits -- before you need them.",
            "Without a plan, every trade becomes a fresh guess.",
            "A plan you don't follow is just a wish.",
            "The goal isn't to be right. It's to follow the plan.",
        ],
    },
    # Third batch of ten trading-principles topics, added once the second
    # batch above completed a full rotation (see story_set_cursor /
    # story_set_fa_cursor in state.json) -- account owner approved this
    # exact list before it went in.
    {
        "topic": "CONFIRMATION BIAS",
        "lines": [
            "You see what you expect to see, not what's actually there.",
            "Looking for a reason to enter is not the same as having one.",
            "A biased eye finds support in every random wiggle.",
            "Play devil's advocate with your own setup before you take it.",
            "The chart doesn't care what you're hoping for.",
        ],
    },
    {
        "topic": "PRE-MARKET ROUTINE",
        "lines": [
            "Same checklist, every session -- that's what makes it a routine.",
            "Mark your key levels before the first candle forms.",
            "Know today's news events before you know today's entry.",
            "A clear head beats a rushed click.",
            "Prepare like today is the only trade that matters.",
        ],
    },
    {
        "topic": "SPREAD & SLIPPAGE",
        "lines": [
            "The price you click isn't always the price you get.",
            "Wider spreads during news aren't a glitch -- they're the cost of volatility.",
            "A scalper who ignores spread is trading on a loss from the start.",
            "Slippage adds up quietly across a hundred trades.",
            "Check the spread before you judge the setup.",
        ],
    },
    {
        "topic": "DEMO VS LIVE",
        "lines": [
            "The chart looks the same. Your hands don't feel the same.",
            "Real money adds a variable no demo account can simulate: you.",
            "Demo discipline often disappears the moment risk becomes real.",
            "Test the strategy on demo. Test yourself on a small live size.",
            "If live trading changes your decisions, the problem isn't the market.",
        ],
    },
    {
        "topic": "MASTER ONE STRATEGY",
        "lines": [
            "Ten half-learned systems lose to one you actually understand.",
            "Every new strategy resets your learning curve to zero.",
            "Depth beats variety in the first few years.",
            "Know exactly why your setup works before you add another one.",
            "Mastery looks boring from the outside.",
        ],
    },
    {
        "topic": "CONSISTENCY OVER PREDICTION",
        "lines": [
            "You don't need to predict the market. You need to repeat a process.",
            "A trader who's right once looks lucky. A trader who's consistent looks skilled.",
            "Small, repeatable edges compound. Big predictions rarely do.",
            "Consistency is a system. Prediction is a guess with confidence.",
            "Do the same right thing a hundred times, not the perfect thing once.",
        ],
    },
    {
        "topic": "ECONOMIC CALENDAR",
        "lines": [
            "Trading through NFP without checking the calendar isn't bold -- it's blind.",
            "High-impact news can move gold before you finish reading the headline.",
            "Mark red-flag events the night before, not five minutes before.",
            "No calendar check is itself a trading decision -- usually a bad one.",
            "Some of the best trades are the ones you skip on news days.",
        ],
    },
    {
        "topic": "PROTECT THE WIN",
        "lines": [
            "A winning trade can still end as a losing one if you don't manage it.",
            "Move your stop to breakeven once the trade proves you right.",
            "Greed turns a solved trade back into an open risk.",
            "Lock in progress before you reach for more.",
            "Protecting a gain takes more discipline than chasing one.",
        ],
    },
    {
        "topic": "IGNORE THE NOISE",
        "lines": [
            "Every signal seller online claims the next move is obvious.",
            "Your plan doesn't need a hundred opinions, it needs you to follow it.",
            "Social media timing is entertainment, not a strategy.",
            "If everyone's shouting the same trade, ask who's left to buy it.",
            "Mute the noise. Trust the process you already built.",
        ],
    },
    {
        "topic": "WEEKLY REVIEW",
        "lines": [
            "A week of trades without review is a week of lessons wasted.",
            "Look for the pattern in your losses, not just the excuse.",
            "Celebrate the process that worked, not just the trade that worked.",
            "Ten minutes of honest review beats an hour of chart-watching.",
            "What got better this week? What still needs work?",
        ],
    },
]

# Persian equivalents of HOOKS -- used on Persian-language days (see
# ENGLISH_WEEKDAYS in main.py). The first 16 are the same order/meaning as
# the English list; a second batch (FA-only, no EN counterpart) was added
# 2026-12-08 after the account owner caught a repeated hook/tip/cta combo
# in a reel caption -- this pool was far smaller than the story-topic pool
# and cycled back around in ~2 weeks. See TIPS_FA for the same fix.
HOOKS_FA = [
    "طلا دروغ نمی‌گه. شاید استراتژیت دروغ بگه.",
    "۳ ثانیه وقت بذار و طلا رو چک کن، قبل از معامله.",
    "ستاپی از طلا که بیشتر معامله‌گرها ازش رد می‌شن.",
    "چرا XAU/USD این هفته معامله‌گرها رو غافلگیر می‌کنه.",
    "طلا داره یک داستان رو تعریف می‌کنه. داری می‌خونیش؟",
    "این همون سطحیه که معامله‌گرهای طلا بهش زل زدن.",
    "دیگه حدس نزن طلا کجا می‌ره.",
    "هر پیپ طلا یک دلیل داره. اینم یکیش.",
    "بازار حرکت کرد. برنامه‌ت هم حرکت کرد؟",
    "قبل از معامله‌ی بعدی طلات، این رو بخون.",
    "بیشتر معامله‌گرهای طلا از تردید خودشون می‌بازن، نه از بازار.",
    "این چیزیه که یک برنامه رو از یک آرزو جدا می‌کنه.",
    "طلا به صبر بیشتر از سرعت پاداش می‌ده.",
    "چارت از قبل بهت گفته بود. گوش دادی؟",
    "یک ستاپ تمیز، به یک کپشن پرسروصدا نیاز نداره.",
    "بزرگ‌ترین درسِ تو از یک معامله‌ی ضررده چی بوده؟",
    "طلا امروز یک سوال از تو پرسید. جوابت چی بود؟",
    "همه به یک چارت نگاه می‌کنن؛ همه یک تصمیم نمی‌گیرن.",
    "اگه امروز معامله نکنی، هیچی از دست ندادی.",
    "یک خط روی چارت، گاهی مهم‌تر از صد خبره.",
    "طلا امروز صبر رو تست می‌کنه، نه مهارت رو.",
    "بهترین معامله‌ی امروزت، شاید همونی باشه که نکردی.",
    "چارت طلا امروز آروم‌تر از چیزیه که فکر می‌کنی.",
    "یک سطح قیمتی هست که همه منتظرشن -- می‌دونی کجاست؟",
    "طلا امروز یک الگوی قدیمی رو تکرار می‌کنه.",
    "قبل از اینکه وارد شی، از خودت بپرس: پلنم چی می‌گه؟",
]

# Persian equivalents of TIPS. Second batch (FA-only) added 2026-12-08,
# see HOOKS_FA comment above -- account owner asked for popular forex
# trading-problem/method topics here specifically, not bot-promo lines
# (those stay in CTAS_FA, left untouched).
TIPS_FA = [
    "طلا معمولاً دور و بر انتشار CPI و NFP آمریکا واکنش شدید نشون می‌ده -- تو تقویمت علامت بزن.",
    "معمولاً یک دلار قوی (DXY) روی طلا فشار نزولی می‌ذاره، و برعکس.",
    "اعداد رند مثل ۲۰۰۰ یا ۲۳۰۰ دلار معمولاً به‌عنوان حمایت/مقاومت روانی روی XAU/USD عمل می‌کنن.",
    "مدیریت ریسک از پیش‌بینی مهم‌تره: حد ضررت رو قبل از ورود مشخص کن، نه بعدش.",
    "طلا معمولاً برعکس بازده واقعی حرکت می‌کنه -- ارزش داره کنار چارت قیمت دنبالش کنی.",
    "بیش‌ازحد معامله کردن تو سشن کم‌حجم آسیا، یک اشتباه رایج تو معامله‌ی طلاست.",
    "یک ژورنال معاملاتی، معاملات تصادفی رو به یک فرآیند قابل‌تکرار تبدیل می‌کنه.",
    "نوسان دور و بر جلسات FOMC بالا می‌ره -- حجم پوزیشنت رو متناسب باهاش تنظیم کن.",
    "حمایت و مقاومت، ناحیه‌ن نه خط‌های دقیق. به معاملاتت فضای نفس‌کشیدن بده.",
    "بهترین ستاپ هم بدون نظمِ رعایتِ قوانین خودت، بی‌ارزشه.",
    "رنج روزانه‌ی طلا قبل از خبرهای مهم فشرده می‌شه -- چارت ساکت به معنی چارت مرده نیست.",
    "همبستگی به معنی علیت نیست، ولی DXY، بازده، و طلا به‌ندرت جدا از هم حرکت می‌کنن.",
    "یک معامله‌ی ازدست‌رفته هیچی برات هزینه نداره. یک معامله‌ی بد می‌تونه هفته‌ها برات هزینه داشته باشه.",
    "یک بار بک‌تست کردن یک ستاپ، اعتبارسنجی نیست -- ثبات در طول زمانه که اعتبار میاره.",
    "تایم‌فریم بالاتر جهت رو می‌گه، تایم‌فریم پایین‌تر زمان ورود رو.",
    "اسپرد طلا دور اخبار مهم معمولاً بازتر می‌شه -- حجمت رو باهاش هماهنگ کن.",
    "یک معامله‌ی خوب با نتیجه‌ی بد، هنوز یک معامله‌ی خوبه.",
    "طلا و نفت گاهی هم‌جهت حرکت می‌کنن، نه همیشه -- همبستگی ثابت نیست.",
    "حجم معاملاتی کم، یعنی حرکت قیمت قابل‌اعتماد نیست.",
    "هر کندل یک داستانه؛ عجله نکن که بفهمی آخرش چی می‌شه.",
    "ریسک به ریوارد زیر ۱:۱، به‌ندرت ارزش معامله کردن داره.",
    "طلا به اخبار ژئوپلیتیک حساس‌تر از اکثر دارایی‌های دیگه‌ست.",
    "یک استراتژی خوب، تو بازار نامناسب هم ممکنه ضرر بده -- این یعنی استراتژی بده نیست.",
    "قبل از باز کردن پوزیشن، حد ضررت رو بنویس، نه فقط تو ذهنت نگه‌دار.",
    "بیشتر ضررهای تازه‌کارها از اندازه‌ی پوزیشن میاد، نه از جهت اشتباه.",
    "FOMO باعث می‌شه بعد از یک حرکت بزرگ، دقیقاً سر قله وارد شی.",
    "اوورتریدینگ معمولاً نشونه‌ی خستگی یا بی‌برنامگیه، نه فرصت واقعی بازار.",
    "لوریج بالا، ضررهای کوچیک رو هم بزرگ می‌کنه -- نه فقط سودها رو.",
    "معامله‌گرهای موفق، تعداد معامله‌ی کمتر ولی کیفیت بالاتر دارن.",
    "اکثر استراتژی‌ها جواب می‌دن؛ چیزی که جواب نمی‌ده، بی‌نظمی توی اجراست.",
    "انتقام گرفتن از بازار بعد از یک ضرر، معمولاً ضرر دوم رو هم می‌سازه.",
    "تحلیل زیاد، گاهی دقیقاً همون چیزیه که تصمیم‌گیری رو فلج می‌کنه.",
    "نوسان‌های کوچیک رو با نوسان‌های تعیین‌کننده قاطی نکن -- همه حرکت‌ها هم‌ارزش نیستن.",
    "خیلی‌ها دنبال ستاپ کامل می‌گردن؛ ستاپ کامل وجود نداره، فقط ریسک کنترل‌شده هست.",
]

# Persian equivalents of CTAS.
CTAS_FA = [
    "می‌خوای معاملات طلات بدون هیچ احساسی اجرا بشه؟ به کانال تلگرام تو بایوم بپیوند -- دسترسی ۶ ماهه و ۱ ساله موجوده.",
    "من با ربات خودم روی طلا معامله می‌کنم. از تلگرام تو بایو بگیرش، یا مستقیم دایرکت بده.",
    "خسته شدی از دید زدن چارت تمام روز؟ رباتم این کار رو برات می‌کنه. برای گزینه‌های اشتراک، تلگرام تو بایو.",
    "استراتژی طلات رو دقیقاً مثل من خودکار کن -- لینک تلگرام تو بایو، یا برای جزئیات دایرکت بده.",
    "ثبات از احساسات مهم‌تره. برای همینه با ربات خودم معامله می‌کنم -- پلن‌های ۶ ماهه و ۱ ساله باز، لینک تو بایو.",
    "هر سیگنالی که پست می‌کنم، ربات خودم اجراش می‌کنه -- بدون کلیک دستی، بدون تردید. لینک تو بایو.",
    "با بروکر یا پراپ‌فرم تو کار می‌کنه، فقط حجم معامله رو تو مشخص کن. برای شروع پیام بده.",
    "یک پریست آماده‌ی XAUUSD، تست‌شده و بهینه -- لایسنس ۶ ماهه یا ۱ ساله، با پشتیبانی کامل.",
    "دیگه تمام روز چارت نگاه نکن. بذار ربات برنامه رو معامله کنه، تو زندگیت رو بکن. لینک تو بایو.",
    "همون سیگنال‌ها، بدون تأخیر، بدون احساس -- این چیزیه که خودکارسازی بهت می‌ده. برای جزئیات دایرکت بده.",
    "بدون ترس، بدون طمع -- فقط منطق. نقطه‌ی ورود و خروج هر معامله از قبل محاسبه می‌شه، نه وسط معامله. لینک تو بایو.",
    "ورود دقیق، خروج دقیق، بدون هیچ احساسی -- کل مزیتش همینه. برای دسترسی، تلگرام تو بایو.",
]

# Persian equivalent of DISCLAIMER -- appended to every Persian-day caption
# instead of the English one. Same legal/ethical content, not a paraphrase.
DISCLAIMER_FA = (
    "⚠️ این محتوا فقط آموزشیه و مشاوره‌ی مالی نیست. "
    "معامله‌ی طلا/فارکس ریسک بالایی داره و ممکنه برای همه مناسب نباشه. "
    "عملکرد گذشته تضمینی برای نتایج آینده نیست."
)

# Persian equivalents of STORY_SETS -- same 8 topics, same order, faithful
# translation (not word-for-word) so each day's 5 Persian stories form one
# connected thread too, not disconnected one-liners.
STORY_SETS_FA = [
    {
        "topic": "اول ریسک",
        "lines": [
            "قبل از ورود، خروجت رو بدون.",
            "۱٪ ریسک کن، نه کل هفته‌ت رو.",
            "حد ضررت اختیاری نیست.",
            "اول سرمایه‌ت رو حفظ کن، بعد رشدش بده.",
            "یک سود کوچیک، از یک ضرر بزرگ بهتره.",
        ],
    },
    {
        "topic": "بعد از یک ضرر",
        "lines": [
            "تازه ضرر کردی. سریع برنگرد تو معامله.",
            "چارت رو ببند. نفس بکش. ریست کن.",
            "یک ضرر فقط یک داده‌ست، نه یک حکم.",
            "معامله رو بررسی کن، خودت رو سرزنش نکن.",
            "فقط وقتی ذهنت آرومه، برگرد.",
        ],
    },
    {
        "topic": "چرا خودکارش کردیم",
        "lines": [
            "هر سیگنالی که پست می‌کنیم، رباتمون اجراش می‌کنه.",
            "بدون کلیک دستی. بدون تردید.",
            "روی MT5، روی کامپیوترت اجرا می‌شه -- نه گوشیت.",
            "با هر بروکر و هر پراپ‌فرمی کار می‌کنه.",
            "لایسنس ۶ ماهه یا ۱ ساله. لینک تو بایو.",
        ],
    },
    {
        "topic": "صبر جواب می‌ده",
        "lines": [
            "طلا به صبر بیشتر از سرعت پاداش می‌ده.",
            "گاهی بهترین معامله، معامله نکردنه.",
            "یک ستاپ خوب، از ده تا معامله‌ی تصادفی بهتره.",
            "حوصله سر رفتن دلیل ورود نیست.",
            "نظم از هر جایی جواب می‌ده -- پشت میز یا لب ساحل.",
        ],
    },
    {
        "topic": "چارت رو بخون",
        "lines": [
            "پرایس اکشن تنها حقیقته.",
            "حمایت و مقاومت، ناحیه‌ن نه خط‌های دقیق.",
            "چارت ساکت به معنی چارت مرده نیست.",
            "نوسان دور و بر خبرهای مهم بالا می‌ره -- حجمت رو کم کن.",
            "چارت از قبل بهت گفته بود. گوش دادی؟",
        ],
    },
    {
        "topic": "احساسات هزینه داره",
        "lines": [
            "ترس، سود رو زود می‌بنده.",
            "طمع، ضرر رو طولانی نگه می‌داره.",
            "احساسات، هزینه‌ی واقعیِ اسپردن.",
            "بدون احساس. فقط منطق و دقت.",
            "برای همینه که رباتمون معامله می‌گیره، نه ما.",
        ],
    },
    {
        "topic": "سطح‌ها رو بشناس",
        "lines": [
            "اعداد رند مثل ۲۰۰۰ دلار مثل آهن‌ربان.",
            "DXY بالا، طلا پایین. معمولاً.",
            "روزهای CPI و NFP طلا رو شدید حرکت می‌دن.",
            "بازده واقعی و طلا به‌ندرت تنها حرکت می‌کنن.",
            "قبل از نقطه‌ی ورود، تقویم رو بشناس.",
        ],
    },
    {
        "topic": "ورود دقیق، خروج دقیق",
        "lines": [
            "هر ورود، هر خروج -- محاسبه‌شده، نه حدسی.",
            "بدون ترس، بدون طمع -- فقط منطق.",
            "سطح‌های از پیش محاسبه‌شده. بدون کلیک دستی.",
            "سیگنال میاد. معامله میره. هر بار همون فرآیند.",
            "این چیزیه که خودکارسازی بهت می‌ده. لینک تو بایو.",
        ],
    },
    {
        "topic": "فکت‌های ترید",
        "lines": [
            "هر روز ۹.۵ تریلیون دلار توی بازار فارکس جابه‌جا می‌شه.",
            "با این‌حال ۷۴ تا ۸۹ درصد معامله‌گرهای خرد ضرر می‌کنن.",
            "بعد از ۵ سال، فقط ۵ تا ۷ درصد معامله‌گرها هنوز سودده‌ن.",
            "وقتی نصف حساب از دست بره، معمولاً ظرف ۹۰ روز بقیه‌ش هم می‌ره.",
            "ژانویه ۲۰۲۶: طلا برای اولین‌بار در تاریخ از ۵٬۶۰۰ دلار رد شد.",
        ],
    },
    # Persian equivalents of the 10 new trading-principles sets above --
    # same order/meaning, faithful translation not word-for-word.
    {
        "topic": "نسبت ریسک به ریوارد",
        "lines": [
            "نرخ برد اون‌قدری که فکر می‌کنی مهم نیست.",
            "با ۴۰٪ برد هم می‌شه سودده بود.",
            "چیزی که مهمه، نسبت ریسک به ریورده.",
            "هر بار ۱ دلار ریسک کن برای ۲ دلار یا بیشتر سود.",
            "قبل از معامله حساب کن، نه بعدش.",
        ],
    },
    {
        "topic": "اندازه‌ی پوزیشن",
        "lines": [
            "حجم معامله حس نیست، محاسبه‌ست.",
            "درصد ثابتی از حساب رو ریسک کن، نه یک حجم ثابت.",
            "یک حساب ۱۰هزار دلاری با یک حساب ۱هزار دلاری حجم یکسان نمی‌خوان.",
            "فاصله‌ی حد ضررت، حجم معامله‌ت رو تعیین می‌کنه.",
            "ریسک یکسان توی هر معامله -- همینه هدف.",
        ],
    },
    {
        "topic": "تحلیل چند تایم‌فریم",
        "lines": [
            "چارت روزانه داستان رو نشون می‌ده. چارت ساعتی جمله رو.",
            "همراه با روند تایم‌فریم بالا معامله کن.",
            "تایم‌فریم پایین رو فقط برای ورودت استفاده کن.",
            "مقابل روند بزرگ‌تر رفتن، مثل مقابل جزر و مده.",
            "اول دور شو، بعد نزدیک.",
        ],
    },
    {
        "topic": "ترید به‌عنوان کسب‌وکار",
        "lines": [
            "یک کسب‌وکار برنامه داره. تریدینگ تو هم باید داشته باشه.",
            "آمارت رو مثل یک کسب‌وکار دنبال کن.",
            "اول قانون، بعد غریزه.",
            "هیچ کسب‌وکاری بدون مدیریت ضرر دوام نمیاره.",
            "باهاش مثل یک کسب‌وکار رفتار کن، نه یک بلیط بخت‌آزمایی.",
        ],
    },
    {
        "topic": "مدیریت دوره‌ی ضرر",
        "lines": [
            "هر معامله‌گری دوره‌ی ضرر داره. حتی خوب‌هاش.",
            "وقتی ضررها جمع شد، حجمت رو کم کن.",
            "دوره‌ی ضرر یعنی آروم‌تر برو، نه تندتر.",
            "اول چیزی که مونده رو حفظ کن، بعد دنبال جبران باش.",
            "جبران با ریسک کمتر شروع می‌شه، نه شرط بزرگ‌تر.",
        ],
    },
    {
        "topic": "روند در مقابل رنج",
        "lines": [
            "هر استراتژی تو هر بازاری جواب نمی‌ده.",
            "روند به صبر پاداش می‌ده. رنج به دقت.",
            "استراتژی‌های breakout تو بازار رنج ضعیف عمل می‌کنن.",
            "قبل از ورود بدون تو کدومشی.",
            "چارت بهت می‌گه. اول بخونش.",
        ],
    },
    {
        "topic": "ترس از دست دادن فرصت",
        "lines": [
            "کندل حرکت کرده. چیز زیادی از دست ندادی.",
            "دنبال قیمت دواندن، ورود دیر رو به ضرر زود تبدیل می‌کنه.",
            "اگه یک حرکت رو از دست دادی، همیشه یکی دیگه هست.",
            "FOMO حد ضرر نداره.",
            "برای ستاپ خودت صبر کن، نه برای جمعیت.",
        ],
    },
    {
        "topic": "اهرم",
        "lines": [
            "اهرم مزیت نمی‌سازه، مزیتِ موجودت رو چند برابر می‌کنه.",
            "همون اهرمی که سودت رو دوبرابر می‌کنه، ضررت رو هم دوبرابر می‌کنه.",
            "اهرم بالا، حجم پایین -- وگرنه سریع جمع می‌شه.",
            "اهرم یک ابزاره، نه یک میان‌بر.",
            "بهش احترام بذار، وگرنه بهت احترام نمی‌ذاره.",
        ],
    },
    {
        "topic": "نشست‌های معاملاتی و نقدینگی",
        "lines": [
            "همه‌ی ساعت‌ها برای طلا یکسان نیستن.",
            "overlap لندن و نیویورک حجم واقعی رو میاره.",
            "سشن آسیا معمولاً فقط رنج می‌زنه.",
            "نقدینگی کم یعنی اسپرد بازتر و حرکت‌های الکی.",
            "وقتی بازار واقعاً در حال معامله‌ست معامله کن.",
        ],
    },
    {
        "topic": "بک‌تست قبل از ریسک واقعی",
        "lines": [
            "قبل از اینکه با پول واقعی بهش اعتماد کنی، ایده رو تست کن.",
            "تاریخ تکرار نمی‌شه، ولی ستاپ‌ها اغلب تکرار می‌شن.",
            "یک مزیتِ بک‌تست‌شده از یک حس دلی بهتره.",
            "اگه رو چارت‌های قدیمی جواب نده، فردا هم جواب نمی‌ده.",
            "اول رو کاغذ ثابتش کن، بعد با سرمایه.",
        ],
    },
    # Persian equivalents of the second batch of ten topics above -- same
    # order/meaning, faithful translation not word-for-word.
    {
        "topic": "انواع سفارش",
        "lines": [
            "سفارش مارکت همین الان، با هر قیمتی که موجوده، اجرا می‌شه.",
            "سفارش لیمیت فقط با قیمت تو، یا بهتر، پر می‌شه.",
            "سفارش استاپ وقتی قیمت به سطحی که تعیین کردی برسه، فعال می‌شه.",
            "بیشتر اشتباه‌های گرون از استفاده‌ی اشتباه از این‌ها تو زمان غلط میاد.",
            "قبل از معامله‌ی بعدیت، هر سه رو خوب بشناس.",
        ],
    },
    {
        "topic": "همبستگی بازارها",
        "lines": [
            "طلا به‌ندرت تنها حرکت می‌کنه.",
            "معمولاً یک دلار قوی‌تر، طلا رو پایین می‌کشه، و برعکس.",
            "بازده واقعی اغلب برعکس قیمت طلا حرکت می‌کنه.",
            "DXY و بازده‌ها رو کنار چارت طلا دنبال کن، نه به‌جاش.",
            "همبستگی به معنی علیت نیست، ولی نادیده گرفتنش اشتباهه.",
        ],
    },
    {
        "topic": "معامله دور اخبار مهم",
        "lines": [
            "NFP، CPI، و FOMC می‌تونن طلا رو تو یک دقیقه ۱٪ جابه‌جا کنن.",
            "درست قبل از انتشار خبر، اسپردها باز و لغزش قیمت زیاد می‌شه.",
            "خیلی از حرفه‌ای‌ها ساده فقط تو این بازه کنار می‌کشن.",
            "اگه معامله کردی، حجمت رو کم و حد ضررت رو بازتر کن.",
            "هر وقت نوسان زیاد شد، یک پلن از یک حدس بهتره.",
        ],
    },
    {
        "topic": "ژورنال معاملاتی",
        "lines": [
            "معامله‌ای که ثبتش نکنی، محکومی که تکرارش کنی.",
            "ژورنال، معاملات تصادفی رو به یک فرآیند قابل‌تکرار تبدیل می‌کنه.",
            "هر بار ستاپ، دلیل، و نتیجه رو بنویس.",
            "الگوهای ضررهات رو روی کاغذ زودتر از تو ذهنت می‌بینی.",
            "هفتگی مرور کن، ماهانه اصلاح کن، همیشه بهتر شو.",
        ],
    },
    {
        "topic": "انضباط احساسی",
        "lines": [
            "معامله‌ی انتقامی یک ضرر رو به سه تا تبدیل می‌کنه.",
            "بازار نمی‌دونه داری سعی می‌کنی پولت رو پس بگیری.",
            "بعد از یک ضرر، قبل از معامله‌ی بعدی یک قدم کنار برو.",
            "صبر منفعل نیست -- سخت‌ترین مهارت تو تریده.",
            "پلنت باید معامله رو تصمیم بگیره، نه حالت.",
        ],
    },
    {
        "topic": "سطوح حمایت و مقاومت",
        "lines": [
            "یک سطح، خط نیست -- یک ناحیه‌ست.",
            "قیمت بیشتر به نواحی احترام می‌ذاره تا اعداد دقیق.",
            "هرچی یک سطح بیشتر نگه داشته، معامله‌گرهای بیشتری زیر نظرش دارن.",
            "مقاومت شکسته‌شده، اغلب حمایت جدید می‌شه.",
            "نواحیت رو قبل از شروع سشن مشخص کن، نه وسطش.",
        ],
    },
    {
        "topic": "ساختار بازار",
        "lines": [
            "سقف‌ها و کف‌های بالاتر -- یعنی روند صعودی، به زبون ساده.",
            "شکست ساختار اغلب اولین سرنخ تغییر روندـه.",
            "تا وقتی خلافش ثابت نشه، هم‌جهت با ساختار معامله کن.",
            "معاملات خلاف روند به شواهد قوی‌تر نیاز دارن، نه فقط حدس.",
            "ساختار، داستانی که قیمت داره از قبل می‌نویسه رو بهت می‌گه.",
        ],
    },
    {
        "topic": "بیش‌ازحد معامله کردن",
        "lines": [
            "معامله‌ی بیشتر به‌ندرت یعنی سود بیشتر.",
            "حوصله سررفتن، سیگنال معاملاتی نیست.",
            "یک ستاپ تمیز بهتر از پنج تای متوسطه.",
            "بیش‌ازحد معامله کردن معمولاً درست بعد از یک برد یا باخت بزرگ سر می‌زنه.",
            "کیفیت ورودها مهم‌تر از تعداد معاملاتـه.",
        ],
    },
    {
        "topic": "جای درست حد ضرر",
        "lines": [
            "حد ضرر خیلی تنگ، با نویز بازار می‌زنتت بیرون.",
            "حد ضرر خیلی باز، یک ضرر کوچیک رو به یک ضرر بزرگ تبدیل می‌کنه.",
            "جایی بذارش که ستاپت غلط می‌شه، نه جایی که حس امنیت می‌کنی.",
            "پشت ساختار، نه پشت امید.",
            "هر معامله قبل از هر چیز دیگه، به یک حد ضرر نیاز داره.",
        ],
    },
    {
        "topic": "داشتن پلن معاملاتی",
        "lines": [
            "پلن معاملاتی، تصمیم‌ها رو به روتین تبدیل می‌کنه.",
            "قوانین ورود، خروج، و محدودیت ریسکت رو -- قبل از نیاز -- بنویس.",
            "بدون پلن، هر معامله یک حدس تازه می‌شه.",
            "پلنی که دنبالش نکنی، فقط یک آرزوئه.",
            "هدف درست بودن نیست. هدف دنبال کردن پلنه.",
        ],
    },
    # Third batch of ten -- Persian equivalents, same order as the English
    # list above, account owner approved.
    {
        "topic": "تعصب تأییدی",
        "lines": [
            "چیزی رو می‌بینی که انتظارشو داری، نه چیزی که واقعاً هست.",
            "دنبال دلیل برای ورود بودن، با داشتن دلیل واقعی فرق داره.",
            "یک چشم متعصب، تو هر نوسان تصادفی هم حمایت پیدا می‌کنه.",
            "قبل از گرفتن ستاپ، یک‌بار نقش مخالفش رو بازی کن.",
            "چارت اهمیتی نمی‌ده که تو چی امیدواری.",
        ],
    },
    {
        "topic": "روتین قبل از بازار",
        "lines": [
            "یک چک‌لیست ثابت تو هر سشن -- همینه که یک روتین می‌سازه.",
            "قبل از شکل‌گیری اولین کندل، سطوح کلیدیت رو مشخص کن.",
            "قبل از اینکه ورودِ امروز رو بدونی، اخبار امروز رو بدون.",
            "ذهن آروم، از کلیک عجولانه بهتره.",
            "طوری آماده شو که انگار امروز تنها معامله‌ی مهمته.",
        ],
    },
    {
        "topic": "اسپرد و اسلیپیج",
        "lines": [
            "قیمتی که کلیک می‌کنی، همیشه قیمتی نیست که می‌گیری.",
            "اسپرد بالا موقع اخبار باگ نیست -- هزینه‌ی نوسانه.",
            "اسکلپری که اسپرد رو نادیده بگیره، از همون اول با ضرر معامله می‌کنه.",
            "اسلیپیج آروم‌آروم، تو صد تا معامله جمع می‌شه.",
            "قبل از قضاوت درباره‌ی ستاپ، اسپرد رو چک کن.",
        ],
    },
    {
        "topic": "دمو در مقابل واقعی",
        "lines": [
            "چارت همونه. ولی دستات همون حس رو ندارن.",
            "پول واقعی یه متغیر اضافه می‌کنه که هیچ دمویی نمی‌تونه شبیه‌سازیش کنه: خودت.",
            "نظمِ دمو، معمولاً همون لحظه‌ای که ریسک واقعی می‌شه، ناپدید می‌شه.",
            "استراتژی رو تو دمو تست کن. خودت رو با حجم کوچیک تو واقعی تست کن.",
            "اگه معامله‌ی واقعی تصمیماتت رو عوض می‌کنه، مشکل از بازار نیست.",
        ],
    },
    {
        "topic": "تسلط روی یک استراتژی",
        "lines": [
            "ده تا سیستم نیمه‌بلد، از یکی که واقعاً می‌فهمیش می‌بازن.",
            "هر استراتژی جدید، منحنی یادگیریت رو از صفر شروع می‌کنه.",
            "تو سال‌های اول، عمق از تنوع مهم‌تره.",
            "قبل از اضافه‌کردن یه ستاپ جدید، دقیقاً بدون چرا ستاپ فعلیت کار می‌کنه.",
            "تسلط از بیرون، کسل‌کننده به‌نظر می‌رسه.",
        ],
    },
    {
        "topic": "ثبات مهم‌تر از پیش‌بینیه",
        "lines": [
            "لازم نیست بازار رو پیش‌بینی کنی. باید یک فرآیند رو تکرار کنی.",
            "معامله‌گری که یک‌بار درست پیش‌بینی کنه، شانسی به‌نظر می‌رسه. کسی که باثباته، ماهر به‌نظر می‌رسه.",
            "مزیت‌های کوچیک و تکرارشونده جمع می‌شن. پیش‌بینی‌های بزرگ معمولاً نه.",
            "ثبات یک سیستمه. پیش‌بینی یک حدسِ با اعتمادبه‌نفسه.",
            "صد بار کار درست رو انجام بده، نه یک‌بار کار کامل رو.",
        ],
    },
    {
        "topic": "تقویم اقتصادی",
        "lines": [
            "معامله تو NFP بدون چک کردن تقویم، جسارت نیست -- بی‌خبریه.",
            "اخبار مهم می‌تونن طلا رو قبل از تموم‌شدن تیترش حرکت بدن.",
            "رویدادهای پرریسک رو شب قبل علامت بزن، نه پنج دقیقه قبل.",
            "چک‌نکردن تقویم هم خودش یک تصمیم معاملاتیه -- معمولاً بد.",
            "بعضی از بهترین معاملات، همونایی هستن که تو روز خبر ردشون می‌کنی.",
        ],
    },
    {
        "topic": "حفظ یک معامله‌ی سودده",
        "lines": [
            "یک معامله‌ی سودده هم می‌تونه اگه مدیریتش نکنی، ضررده تموم بشه.",
            "وقتی معامله درستیتو ثابت کرد، حد ضررتو به نقطه‌ی سربه‌سر ببر.",
            "طمع، یک معامله‌ی حل‌شده رو دوباره تبدیل به ریسک باز می‌کنه.",
            "قبل از دست‌درازی برای بیشتر، پیشرفتتو قفل کن.",
            "حفظ یک سود، نظم بیشتری از دنبال‌کردنش می‌خواد.",
        ],
    },
    {
        "topic": "نویز شبکه‌های اجتماعی رو نادیده بگیر",
        "lines": [
            "هر فروشنده‌ی سیگنال آنلاین ادعا می‌کنه حرکت بعدی واضحه.",
            "برنامه‌ت به صد تا نظر نیاز نداره، به این نیاز داره که دنبالش کنی.",
            "تایمینگ شبکه‌های اجتماعی سرگرمیه، نه استراتژی.",
            "اگه همه دارن یک معامله رو داد می‌زنن، بپرس کی مونده که بخره.",
            "نویز رو خاموش کن. به فرآیندی که خودت ساختی اعتماد کن.",
        ],
    },
    {
        "topic": "مرور هفتگی عملکرد",
        "lines": [
            "یک هفته معامله بدون مرور، یک هفته درسِ هدررفته‌ست.",
            "دنبال الگو تو ضررهات باش، نه فقط بهونه.",
            "فرآیندی که جواب داد رو جشن بگیر، نه فقط معامله‌ای که جواب داد.",
            "ده دقیقه مرور صادقانه، از یک ساعت دید زدن چارت بهتره.",
            "این هفته چی بهتر شد؟ چی هنوز نیاز به کار داره؟",
        ],
    },
    # Fourth batch, added 2026-11-11 after the account owner noticed the
    # pool had cycled through once (story_set_fa_cursor wrapped to 0) and
    # asked for fresh topics -- approved titles, see conversation.
    {
        "topic": "فرسودگی معامله‌گر",
        "lines": [
            "خسته معامله کردن، با منظم معامله کردن فرق داره.",
            "استراحت، فرار از بازار نیست؛ بخشی از استراتژیه.",
            "ذهن خسته، ریسک رو درست نمی‌بینه.",
            "یک روز مرخصی، گاهی از یک معامله‌ی اضافه نجاتت می‌ده.",
            "بازار فردا هم هست. تو باید سالم بمونی.",
        ],
    },
    {
        "topic": "اعتماد به منبع سیگنال",
        "lines": [
            "هر سیگنالی که می‌بینی، پشتش یک منطق مشخصه یا فقط حدسه؟",
            "سیگنال بدون دلیل، یعنی ریسک بدون کنترل.",
            "ما فقط سیگنالی رو می‌فرستیم که خودمون باهاش معامله می‌کنیم.",
            "شفافیت یعنی بدونی چرا وارد شدی، نه فقط کِی.",
            "برای همینه که رباتمون دقیقاً همون سیگنال رو اجرا می‌کنه -- بدون تغییر.",
        ],
    },
    {
        "topic": "انتخاب بروکر قابل اعتماد",
        "lines": [
            "بروکر اشتباه، حتی با استراتژی درست هم ضررت می‌کنه.",
            "اسپرد پایین بدون اجرای درست سفارش، یعنی هیچی.",
            "رگوله بودن بروکر رو قبل از واریز اول چک کن.",
            "برداشت سریع و بدون دردسر، نشونه‌ی یک بروکر خوبه.",
            "وقت بذار و بروکرت رو درست انتخاب کن، نه عجله‌ای.",
        ],
    },
    {
        "topic": "تفاوت نوسان طلا و جفت‌ارزها",
        "lines": [
            "طلا توی چند دقیقه، به اندازه‌ی یک جفت‌ارز توی یک ساعت حرکت می‌کنه.",
            "حجم معامله‌ت رو برای طلا مثل فارکس حساب نکن.",
            "طلا به اخبار اقتصادی آمریکا حساس‌تر از اکثر جفت‌ارزهاست.",
            "اسپرد طلا معمولاً بیشتره -- توی حجم‌بندیت لحاظش کن.",
            "قوانین یکسان، روی دارایی‌های متفاوت، نتیجه‌ی متفاوت می‌ده.",
        ],
    },
    {
        "topic": "وقتی تحلیلت اشتباه از آب درمیاد",
        "lines": [
            "تحلیل اشتباه، پایان کار نیست؛ بخشی از کاره.",
            "حد ضررت رو برای همین لحظه گذاشتی -- بذار کارش رو بکنه.",
            "اشتباه بودن مشکل نیست؛ توی اشتباه موندن مشکله.",
            "بعد از هر تحلیل غلط، چرایی‌ش رو بنویس، نه فقط نتیجه‌ش رو.",
            "بهترین معامله‌گرها هم زیاد اشتباه می‌کنن -- فرقشون مدیریت ریسکه.",
        ],
    },
    {
        "topic": "صبر برای بسته شدن کندل",
        "lines": [
            "کندل باز، هنوز حرفی برای گفتن نداره.",
            "عجله قبل از بسته شدن کندل، یعنی معامله با نصفه‌ی اطلاعات.",
            "تأیید کندل بسته، فیلتر خیلی از سیگنال‌های کاذبه.",
            "صبر چند دقیقه‌ای، بهتر از ورود و خروج عجولانه‌ست.",
            "اول بسته شه، بعد تصمیم بگیر.",
        ],
    },
    {
        "topic": "تفاوت معامله‌گر حرفه‌ای و تازه‌کار",
        "lines": [
            "تازه‌کار دنبال سیگنال بعدیه؛ حرفه‌ای دنبال ستاپ درسته.",
            "تازه‌کار بعد از ضرر انتقام می‌گیره؛ حرفه‌ای ریست می‌کنه.",
            "حرفه‌ای مدیریت ریسک رو قبل از سود می‌بینه.",
            "تازه‌کار روی نتیجه تمرکز می‌کنه؛ حرفه‌ای روی فرآیند.",
            "فاصله‌ی بین این دوتا، فقط زمان و انضباطه.",
        ],
    },
    {
        "topic": "زمان مناسب افزایش حجم معامله",
        "lines": [
            "حجم معامله‌ت رو با هر سود بزرگ، دوبرابر نکن.",
            "رشد حساب باید مثل پله باشه، نه پرش.",
            "قبل از افزایش حجم، ثبات نتایجت رو توی چند ماه بررسی کن.",
            "حجم زیاد روی یک استراتژی ناپایدار، فقط ضرر رو بزرگ‌تر می‌کنه.",
            "حجمت رو بر اساس اعتماد به استراتژی بالا ببر، نه هیجان.",
        ],
    },
    # Fifth batch, added 2026-11-22 after the fourth batch (above) also ran
    # out and story_set_fa_cursor wrapped back to index 0 -- account owner
    # asked for 10 fresh topics at a time going forward (not 14), approved
    # these titles, see conversation.
    {
        "topic": "تایم‌فریم مناسب برای شروع",
        "lines": [
            "تایم‌فریم بالا رو برای مسیر، تایم‌فریم پایین رو برای ورود ببین.",
            "تازه‌کارها معمولاً روی تایم‌فریم‌های خیلی پایین گیج می‌شن.",
            "یک تایم‌فریم اصلی انتخاب کن و روش تسلط پیدا کن، نه ده‌تا همزمان.",
            "تایم‌فریم بالاتر، نویز کمتر و سیگنال تمیزتر می‌ده.",
            "قبل از تغییر تایم‌فریم، از خودت بپرس چرا.",
        ],
    },
    {
        "topic": "مدیریت چندین معامله‌ی همزمان",
        "lines": [
            "باز بودن چند معامله، یعنی ریسک کل حسابت رو جمع بزن، نه هر معامله رو جدا.",
            "همبستگی بین معامله‌های باز، یعنی ریسک واقعیت از چیزی که فکر می‌کنی بیشتره.",
            "برای هر معامله‌ی جدید، ریسک کل باز رو دوباره حساب کن.",
            "چند معامله‌ی همزمان بدون برنامه، یعنی چند ریسک کنترل‌نشده.",
            "تعداد معامله‌های باز رو محدود کن، نه فقط حجم هرکدومو.",
        ],
    },
    {
        "topic": "برنامه برای زمانی که بازار بسته‌ست",
        "lines": [
            "آخر هفته وقتشه که ژورنال معاملاتیت رو کامل کنی، نه نگران گپ شنبه-یکشنبه باشی.",
            "بازار بسته یعنی فرصتی برای مرور، نه برای برنامه‌ریزی عجولانه‌ی معامله‌ی بعدی.",
            "تعطیلات بازار، بهترین زمان برای یادگیریه، نه بی‌کاری.",
            "پوزیشن باز رو قبل از تعطیلی بزرگ، دوباره ارزیابی کن.",
            "یک برنامه‌ی ثابت برای آخر هفته داشته باش، مثل برنامه‌ی معامله‌ت.",
        ],
    },
    {
        "topic": "تفاوت تحلیل فاندامنتال و تکنیکال",
        "lines": [
            "تکنیکال می‌گه کجا وارد شو؛ فاندامنتال می‌گه چرا این دارایی حرکت می‌کنه.",
            "نادیده گرفتن اخبار مهم، چارت تکنیکالت رو یک‌شبه بی‌اعتبار می‌کنه.",
            "فاندامنتال بدون تکنیکال، یعنی دونستن جهت بدون دونستن زمان.",
            "بهترین معامله‌گرها، هر دو رو با هم می‌بینن، نه یکی رو به‌جای دیگری.",
            "تحلیل تکنیکال نقشه‌ست؛ فاندامنتال، وضع هواست.",
        ],
    },
    {
        "topic": "چرا بک‌تست به‌تنهایی کافی نیست",
        "lines": [
            "بک‌تست نشون می‌ده استراتژی توی گذشته جواب داده، نه این‌که توی هیجان لحظه هم جواب می‌ده.",
            "بازار آینده، دقیقاً مثل دیتای گذشته رفتار نمی‌کنه.",
            "بعد از بک‌تست، فوروارد تست با حساب دمو رو هم رد نکن.",
            "بک‌تست بدون اسپرد و اسلیپیج واقعی، نتیجه‌ی خیلی خوش‌بینانه می‌ده.",
            "اعتماد واقعی به یک استراتژی، از ترکیب بک‌تست و تجربه‌ی زنده میاد.",
        ],
    },
    {
        "topic": "اشتباهات رایج تازه‌واردهای بازار طلا",
        "lines": [
            "تازه‌واردها حجم معامله‌ی طلا رو دقیقاً مثل فارکس حساب می‌کنن -- اشتباه بزرگ.",
            "خیلی‌ها جلسه‌ی معاملاتی مناسب طلا رو نمی‌شناسن و هر ساعتی وارد می‌شن.",
            "نادیده گرفتن تقویم اقتصادی آمریکا، روی طلا هزینه‌ی سنگینی داره.",
            "تازه‌کارها حد ضرر رو خیلی نزدیک می‌ذارن و با نوسان عادی طلا بیرون پرت می‌شن.",
            "طلا بخشنده نیست؛ قبل از ورود واقعی، قوانینش رو یاد بگیر.",
        ],
    },
    {
        "topic": "زمان‌بندی ورود بعد از دریافت سیگنال",
        "lines": [
            "سیگنال که اومد، یعنی فرصت هست -- نه یعنی باید همون ثانیه وارد شی.",
            "قیمت فعلی رو با قیمت سیگنال مقایسه کن؛ خیلی دور شده؟ صبر کن.",
            "ورود دیرهنگام روی یک سیگنال خوب، می‌تونه ریسک به ریوارد رو خراب کنه.",
            "برای همینه که ربات دقیقاً لحظه‌ی درست رو اجرا می‌کنه، نه چند دقیقه بعد.",
            "اگه فرصت ورود رو از دست دادی، دنبال سیگنال بعدی باش، نه دنبال جا ماندن.",
        ],
    },
    {
        "topic": "جلوگیری از ضررهای پشت‌سرهم",
        "lines": [
            "بعد از دو ضرر پشت‌سرهم، حجم معامله رو کم کن، نه بیشتر.",
            "ضررهای متوالی معمولاً نشونه‌ی بازار نامناسب برای استراتژیتن، نه بدشانسی.",
            "یک قانون ساده: بعد از سه ضرر پشت‌سرهم، یک روز استراحت اجباری.",
            "دنبال جبران سریع بودن، دقیقاً همون چیزیه که ضرر بعدی رو می‌سازه.",
            "توقف موقت، بخشی از مدیریت ریسکه، نه شکست.",
        ],
    },
    {
        "topic": "اهمیت تنوع در دارایی‌ها",
        "lines": [
            "همه‌ی سرمایه روی یک دارایی، یعنی همه‌ی ریسک روی یک اتفاق.",
            "طلا و فارکس همیشه هم‌جهت حرکت نمی‌کنن -- همینه که تنوع معنی می‌ده.",
            "تنوع درست، یعنی دارایی‌هایی که همبستگی پایین دارن، نه فقط اسم‌های مختلف.",
            "قبل از اضافه کردن یک دارایی جدید، همبستگیش با باقی پورتفویت رو چک کن.",
            "تنوع، ریسک رو از بین نمی‌بره؛ فقط پخشش می‌کنه.",
        ],
    },
    {
        "topic": "وقتی سیگنال با تحلیل شخصی‌ات فرق داره",
        "lines": [
            "وقتی سیگنال و تحلیل خودت یک‌جا نمی‌رن، اول دلیلش رو پیدا کن، نه این‌که فوری یکی رو کنار بگذاری.",
            "اگه به سیگنال اعتماد داری، نذار تحلیل ناقصت جلوشو بگیره.",
            "تناقض، فرصتیه برای یادگیری، نه فقط برای دودلی.",
            "قانون مشخص داشته باش: کدوم رو جلوتر می‌دونی، سیگنال یا تحلیل شخصی؟",
            "بی‌قانونی توی این تصمیم، دقیقاً جایی‌ئه که بیشترین ضرر رخ می‌ده.",
        ],
    },
    # Sixth batch, added 2026-12-03 after the fifth batch (above) ran out too
    # -- account owner approved these 10 titles, see conversation.
    {
        "topic": "هزینه‌ی سواپ در پوزیشن‌های شبانه",
        "lines": [
            "هر شب که پوزیشن باز می‌مونه، یک هزینه‌ی سواپ ازت کم یا بهت اضافه می‌شه.",
            "سواپ روی طلا معمولاً منفیه -- قبل از نگه‌داشتن شبانه حسابش رو بکن.",
            "معامله‌های اسکلپ معمولاً سواپ رو بی‌اهمیت می‌کنن؛ سوئینگ‌تریدرها نه.",
            "نرخ سواپ بروکرت رو چک کن، هر بروکر عدد متفاوتی داره.",
            "سود کوچیک یک معامله، گاهی با سواپ چند روزه از بین می‌ره.",
        ],
    },
    {
        "topic": "امنیت حساب معاملاتی",
        "lines": [
            "رمز عبور حساب معاملاتیت باید با رمز ایمیلت فرق داشته باشه.",
            "تأیید دومرحله‌ای رو روی حساب بروکر و تلگرامت فعال کن.",
            "هیچ‌وقت اطلاعات ورود حسابت رو با کسی به‌اشتراک نگذار، حتی با \"مدیر سیگنال\".",
            "لینک‌های مشکوک ادعای \"دوبرابر کردن سرمایه\" همیشه یک کلاهبرداری‌ان.",
            "امنیت حساب، بخشی از مدیریت ریسکه، نه یک کار اضافه.",
        ],
    },
    {
        "topic": "ریسک نقدینگی در تعطیلات بزرگ بازار",
        "lines": [
            "قبل از تعطیلات بزرگ مثل کریسمس یا سال نو، نقدینگی بازار به‌شدت کم می‌شه.",
            "اسپردها دور تعطیلات بزرگ‌تر و حرکت قیمت غیرقابل‌پیش‌بینی‌تر می‌شه.",
            "پوزیشن بزرگ رو قبل از یک تعطیلی طولانی، دوباره ارزیابی کن.",
            "خیلی از گپ‌های بزرگ قیمتی، دقیقاً بعد از یک تعطیلی بزرگ اتفاق می‌افتن.",
            "تقویم تعطیلات بازار رو مثل تقویم اقتصادی، از قبل چک کن.",
        ],
    },
    {
        "topic": "چرا VPS برای معامله‌ی خودکار لازمه",
        "lines": [
            "رباتت نمی‌تونه معامله کنه اگه کامپیوترت خاموش یا اینترنتت قطع باشه.",
            "VPS یعنی رباتت ۲۴ ساعته، حتی وقتی تو خوابی، روشن و متصله.",
            "قطعی چند دقیقه‌ای اینترنت خونگی، می‌تونه یک معامله‌ی مهم رو از دست بده.",
            "VPS نزدیک به سرور بروکر، تأخیر اجرای سفارش رو هم کمتر می‌کنه.",
            "برای معامله‌ی خودکار جدی، VPS یک هزینه‌ی ضروریه، نه یک لوکس.",
        ],
    },
    {
        "topic": "سقف ریسک ماهانه‌ی حساب",
        "lines": [
            "یک عدد مشخص بگذار: مثلاً حداکثر ۱۰٪ ضرر در یک ماه، بعدش استراحت.",
            "سقف ریسک ماهانه، از تصمیم‌های هیجانی وسط یک دوره‌ی بد جلوگیری می‌کنه.",
            "رسیدن به سقف ضرر ماهانه شکست نیست؛ نشونه‌ی اینه که سیستم کار می‌کنه.",
            "بدون سقف ماهانه، یک هفته‌ی بد می‌تونه کل سال رو خراب کنه.",
            "سقف ریسک رو قبل از شروع ماه بنویس، نه وسط ضرر دادن.",
        ],
    },
    {
        "topic": "کپی‌تریدینگ و ریسک‌های پنهانش",
        "lines": [
            "کپی کردن معاملات یک نفر دیگه، یعنی ریسک اونو هم کپی می‌کنی، نه فقط سودش رو.",
            "قبل از کپی‌تریدینگ، تاریخچه‌ی دراودان حساب اون معامله‌گر رو ببین، نه فقط سود کل.",
            "تأخیر اجرای کپی، می‌تونه قیمت ورودت رو با قیمت اصلی فرق بده.",
            "هیچ‌وقت کل سرمایه رو روی کپی یک حساب نریز.",
            "کپی‌تریدینگ ابزاره، نه جایگزینی برای یادگیری خودت.",
        ],
    },
    {
        "topic": "چرا نباید همه‌ی سرمایه رو یک‌جا به یک بروکر واریز کرد",
        "lines": [
            "تمرکز کل سرمایه روی یک بروکر، یعنی ریسک اون بروکر رو هم به جان خریدی.",
            "مشکلات برداشت یا توقف فعالیت یک بروکر، بیشتر از چیزی که فکر کنی پیش میاد.",
            "پخش سرمایه بین دو یا چند بروکر رگوله‌شده، یک بیمه‌ی ساده‌ست.",
            "قبل از واریز بزرگ، همیشه ابتدا با یک تست برداشت کوچک شروع کن.",
            "تنوع در بروکر هم بخشی از مدیریت ریسکه، نه فقط تنوع در دارایی.",
        ],
    },
    {
        "topic": "زمان و روش درست برداشت سود",
        "lines": [
            "سودی که برداشت نکنی، هنوز فقط یک عدد روی صفحه‌ست.",
            "یک درصد ثابت از سود رو هر ماه برداشت کن، نه فقط وقتی یادت میاد.",
            "برداشت منظم، وسوسه‌ی افزایش حجم بی‌دلیل رو هم کم می‌کنه.",
            "قانون ساده: سرمایه‌ی اصلی تو حساب بمونه، سود برداشت بشه.",
            "جشن گرفتن یک سود بزرگ با برداشت نکردنش، ریسک از دست دادنش رو هم بالا می‌بره.",
        ],
    },
    {
        "topic": "نقش بانک‌های مرکزی در خرید طلا",
        "lines": [
            "بانک‌های مرکزی از بزرگ‌ترین خریدارهای طلا دنیا هستن، نه فقط معامله‌گرهای خرد.",
            "افزایش خرید طلای بانک‌های مرکزی، معمولاً یک سیگنال بلندمدت صعودیه.",
            "گزارش‌های فصلی شورای طلای جهانی (WGC) این روند رو نشون می‌دن.",
            "تصمیمات بانک‌های مرکزی برای تنوع ذخایر، روی تقاضای بلندمدت طلا اثر می‌ذاره.",
            "این روند کند و بلندمدته -- برای معامله‌ی روزانه زیاد به‌کار نمیاد، اما برای دید کلی مهمه.",
        ],
    },
    {
        "topic": "استفاده از اعلان قیمت به‌جای دیدزدن دائم چارت",
        "lines": [
            "چک کردن چارت هر چند دقیقه، فقط اضطرابت رو بالا می‌بره، نه دقتت رو.",
            "یک اعلان قیمت روی سطح مهمت بگذار و چارت رو ببند.",
            "اعلان قیمت یعنی بازار بهت خبر می‌ده، نه اینکه تو دنبالش بدوی.",
            "اکثر پلتفرم‌ها و حتی تلگرام، امکان اعلان قیمت رایگان دارن.",
            "کمتر دیدن چارت، گاهی یعنی تصمیم‌های بهتر گرفتن.",
        ],
    },
    # Seventh batch, added 2026-12-13 after the sixth batch (above) ran
    # out too -- account owner approved these 10 titles, see conversation.
    {
        "topic": "تفاوت تحلیل سنتیمنت بازار و تحلیل تکنیکال",
        "lines": [
            "سنتیمنت بازار یعنی اکثریت چه فکری می‌کنن؛ تکنیکال یعنی قیمت واقعاً چیکار کرده.",
            "وقتی سنتیمنت خیلی یک‌طرفه می‌شه، اغلب دقیقاً همون‌جا بازار برمی‌گرده.",
            "شاخص‌های سنتیمنت رو به‌تنهایی معامله نکن؛ کنار تکنیکال استفاده‌شون کن.",
            "اکثریت معامله‌گرهای خرد معمولاً در سمت اشتباه بازار وایمیستن.",
            "سنتیمنت بهت می‌گه بازار چی فکر می‌کنه؛ تکنیکال بهت می‌گه کِی وارد شی.",
        ],
    },
    {
        "topic": "اهمیت بک‌تست روی چند جفت‌ارز مختلف",
        "lines": [
            "یک استراتژی که فقط روی طلا جواب می‌ده، لزوماً روی هر جفت‌ارزی جواب نمی‌ده.",
            "بک‌تست روی چند دارایی مختلف، نشون می‌ده استراتژیت واقعاً قویه یا فقط شانسی بوده.",
            "رفتار نوسان هر جفت‌ارز فرق داره -- پارامترهات رو کورکورانه کپی نکن.",
            "اگه استراتژی فقط روی یک دارایی خاص جواب می‌ده، شاید بیش‌برازش (overfitting) شده.",
            "تنوع تست، اعتماد واقعی به یک سیستم معاملاتی می‌سازه.",
        ],
    },
    {
        "topic": "چرا نباید استراتژی رو وسط یک دوره‌ی ضرر عوض کرد",
        "lines": [
            "هر استراتژی خوبی هم دوره‌های ضرر داره -- این طبیعیه، نه نشونه‌ی خرابی.",
            "عوض کردن استراتژی وسط دراودان، معمولاً یعنی از دست دادن داده‌ی کافی برای قضاوت درست.",
            "قبل از کنار گذاشتن یک استراتژی، بپرس: آیا طبق قوانینش اجرا شده یا نه؟",
            "پریدن بین چند استراتژی، یعنی هیچ‌کدوم رو واقعاً امتحان نکردی.",
            "تصمیم برای تغییر استراتژی رو با داده بگیر، نه با احساس ضرر لحظه‌ای.",
        ],
    },
    {
        "topic": "زمان مناسب برای افزایش سرمایه‌ی حساب",
        "lines": [
            "افزایش سرمایه رو با افزایش حجم معامله قاطی نکن -- این دو تا فرق دارن.",
            "قبل از واریز بیشتر، مطمئن شو نتایج فعلیت پایدار بوده، نه شانسی.",
            "سرمایه‌ی بیشتر یعنی ریسک روانی بیشتر -- آماده‌ی اون فشار هستی؟",
            "افزایش پله‌ای سرمایه، امن‌تر از یک واریز بزرگ یک‌باره‌ست.",
            "هیچ‌وقت سرمایه‌ای که بهش برای زندگی نیاز داری رو وارد حساب معاملاتی نکن.",
        ],
    },
    {
        "topic": "تفاوت ریسک سیستماتیک و غیرسیستماتیک در فارکس",
        "lines": [
            "ریسک سیستماتیک کل بازار رو می‌گیره؛ ریسک غیرسیستماتیک فقط مال یک دارایی خاصه.",
            "یک بحران اقتصادی جهانی، نمونه‌ی ریسک سیستماتیکه -- با تنوع هم کامل از بین نمی‌ره.",
            "ریسک غیرسیستماتیک (مثل تصمیم یک بانک مرکزی خاص) رو می‌شه با تنوع کم کرد.",
            "مدیریت ریسک خوب، هر دو نوع رو جدا از هم در نظر می‌گیره.",
            "نادیده گرفتن ریسک سیستماتیک، حتی بهترین استراتژی رو هم آسیب‌پذیر می‌کنه.",
        ],
    },
    {
        "topic": "اهمیت تست پایداری استراتژی در شرایط مختلف بازار",
        "lines": [
            "استراتژی که فقط تو روند قوی جواب می‌ده، تو بازار رنج ممکنه ضرر بده.",
            "قبل از اعتماد کامل، استراتژیت رو تو حداقل چند شرایط متفاوت بازار امتحان کن.",
            "یک استراتژی پایدار، تو نوسان کم و زیاد هر دو قابل‌استفاده‌ست.",
            "تست روی یک دوره‌ی کوتاه، فقط یک شرایط خاص بازار رو نشون می‌ده.",
            "پایداری مهم‌تر از سودآوری بالا تو یک شرایط خاصه.",
        ],
    },
    {
        "topic": "چرا معامله‌گرهای حرفه‌ای از چند حساب مجزا استفاده می‌کنن",
        "lines": [
            "یک حساب برای استراتژی اصلی، یک حساب برای تست ایده‌های جدید -- قاطی‌شون نکن.",
            "جدا کردن حساب‌ها، یعنی یک ایده‌ی ضعیف کل سرمایه‌ت رو به خطر نمی‌ندازه.",
            "ردیابی عملکرد هر استراتژی، وقتی حساب‌ها جدا باشن خیلی راحت‌تره.",
            "حتی حرفه‌ای‌ها هم ایده‌ی جدیدشون رو اول با سرمایه‌ی کوچیک تست می‌کنن.",
            "چند حساب مجزا، نظم روانی هم به همراه داره -- هر حساب قانون خودش رو داره.",
        ],
    },
    {
        "topic": "نقش هوش مصنوعی در تحلیل بازار طلا",
        "lines": [
            "ابزارهای هوش مصنوعی می‌تونن الگوهای قیمتی رو سریع‌تر از چشم انسان پیدا کنن.",
            "هوش مصنوعی جایگزین تصمیم‌گیری نیست؛ فقط دید اضافه‌تری می‌ده.",
            "مدل‌های پیش‌بینی هم مثل هر ابزار دیگه‌ای، می‌تونن اشتباه کنن.",
            "داده‌ی ورودی بد، یعنی خروجی هوش مصنوعی هم غیرقابل‌اعتماده.",
            "بهترین استفاده از AI تو ترید، کنار مدیریت ریسک انسانیه، نه به‌جاش.",
        ],
    },
    {
        "topic": "اشتباه رایج: دنبال کردن چند استراتژی هم‌زمان",
        "lines": [
            "اجرای همزمان چند استراتژی، یعنی هیچ‌کدوم رو درست یاد نمی‌گیری.",
            "هر استراتژی قوانین خودش رو داره -- قاطی کردنشون، نتیجه رو هم قاطی می‌کنه.",
            "تمرکز روی یک استراتژی تا تسلط کامل، سریع‌تر از پریدن بین چندتا جواب می‌ده.",
            "داده‌ی عملکرد چند استراتژی هم‌زمان، تحلیل اشتباهاتت رو سخت‌تر می‌کنه.",
            "اول یکی رو استاد شو؛ بعد اگه خواستی، یکی دیگه رو اضافه کن.",
        ],
    },
    {
        "topic": "چطور از اخبار جعلی و شایعات بازار دوری کنیم",
        "lines": [
            "هر خبری که تو گروه‌های تلگرامی پخش می‌شه، لزوماً واقعی نیست.",
            "قبل از واکنش به یک خبر، منبع اصلیش رو از یک سایت معتبر چک کن.",
            "شایعات معمولاً قبل از خبر رسمی قیمت رو حرکت می‌دن -- مراقب FOMO باش.",
            "اخبار جعلی اغلب برای ایجاد نوسان مصنوعی و به‌دام‌انداختن معامله‌گرهای هیجانی ساخته می‌شن.",
            "منبع خبرت رو محدود به چند منبع معتبر و شناخته‌شده کن، نه هر کانالی.",
        ],
    },
    # Eighth batch, added 2026-12-23 after the seventh batch (above) was one
    # topic from exhausting -- account owner approved these 10 titles,
    # see conversation.
    {
        "topic": "اضافه‌ریسک بعد از چند معامله‌ی موفق پشت‌سرهم",
        "lines": [
            "چند معامله‌ی موفق پشت‌سرهم، مهارتت رو ثابت نمی‌کنه؛ فقط یه دوره‌ی خوبه.",
            "بعد از برد پشت‌سرهم، حجم معامله رو بیشتر کردن یکی از رایج‌ترین اشتباهاته.",
            "اعتماد به نفس زیاد از موفقیت‌های اخیر، معمولاً قبل از ضرر بزرگ میاد.",
            "قانون ریسک ثابت بمونه، چه بعد از برد باشه چه بعد از باخت.",
            "هر معامله رو مستقل از نتیجه‌ی معامله‌ی قبلی بررسی کن، نه با غرور قبلی.",
        ],
    },
    {
        "topic": "چرا نباید حد ضرر رو وسط معامله جابه‌جا کرد",
        "lines": [
            "حد ضرر قبل از ورود تعیین می‌شه، نه وسط معامله که قیمت داره برخلافت می‌ره.",
            "جابه‌جا کردن حد ضرر برای فرار از ضرر، معمولاً ضرر کوچیک رو به ضرر بزرگ تبدیل می‌کنه.",
            "تغییر حد ضرر با یک دلیل فنی از قبل مشخص‌شده، فرق داره با فرار از واقعیت.",
            "هر بار که حد ضررت رو عقب می‌کشی، داری مدیریت ریسکت رو زیر سوال می‌بری.",
            "تصمیم درباره‌ی حد ضرر رو قبل از معامله بگیر، نه وقتی احساسات کنترل دستته.",
        ],
    },
    {
        "topic": "تفاوت تحلیل با الگوهای کندلی و تحلیل با اندیکاتورها",
        "lines": [
            "الگوهای کندلی رفتار لحظه‌ای معامله‌گرها رو نشون می‌دن؛ اندیکاتورها میانگین داده‌های گذشته‌ن.",
            "یک کندل برگشتی قوی، گاهی زودتر از هر اندیکاتوری تغییر روند رو نشون می‌ده.",
            "اندیکاتورها معمولاً با تأخیر واکنش نشون می‌دن چون از داده‌ی قیمتی قبلی ساخته می‌شن.",
            "بهترین نتیجه از ترکیب هر دو میاد، نه از تکیه‌ی کامل به یکی.",
            "یادگیری خوندن کندل، درک اندیکاتورها رو هم عمیق‌تر می‌کنه.",
        ],
    },
    {
        "topic": "تاثیر گزارش‌های تورم (CPI) روی نوسان قیمت طلا",
        "lines": [
            "گزارش CPI یکی از پرنوسان‌ترین لحظات هفته برای بازار طلاست.",
            "تورم بالاتر از پیش‌بینی، معمولاً نوسان شدید و غیرقابل‌پیش‌بینی ایجاد می‌کنه.",
            "خیلی از معامله‌گرهای حرفه‌ای دقیقاً موقع انتشار CPI وارد معامله‌ی جدید نمی‌شن.",
            "اگه پوزیشن باز داری، قبل از زمان انتشار گزارش، ریسکت رو دوباره چک کن.",
            "واکنش اولیه‌ی بازار به CPI گاهی در چند دقیقه برعکس می‌شه -- عجله نکن.",
        ],
    },
    {
        "topic": "نقش نرخ بهره‌ی فدرال‌رزرو در جهت‌گیری بلندمدت طلا",
        "lines": [
            "طلا دارایی بدون بهره‌ست، پس نرخ بهره‌ی بالاتر معمولاً جذابیتش رو کم می‌کنه.",
            "انتظار بازار از تصمیم فدرال‌رزرو، گاهی بیشتر از خود تصمیم روی قیمت اثر می‌ذاره.",
            "دوره‌های کاهش نرخ بهره، تاریخی همراه با رشد بلندمدت قیمت طلا بوده.",
            "نشست‌های FOMC رو تو تقویم اقتصادی علامت بزن؛ این‌جا جهت بلندمدت شکل می‌گیره.",
            "واکنش کوتاه‌مدت به نرخ بهره، می‌تونه کاملاً با روند بلندمدتش فرق داشته باشه.",
        ],
    },
    {
        "topic": "اهمیت تطبیق ساعت معامله با زمان آزاد واقعی معامله‌گر",
        "lines": [
            "اگه سر کار هستی و نمی‌تونی چارت رو زیر نظر بگیری، استراتژی کوتاه‌مدت برات جواب نمی‌ده.",
            "استراتژی‌ت باید با زمان واقعی‌ای که برای بازار داری هماهنگ باشه، نه با برنامه‌ی ایده‌آل.",
            "خیلی از ضررهای غیرضروری از معامله کردن تو ساعت‌هایی میاد که وقت کافی برای نظارت نداری.",
            "اگه زمان محدودی داری، روی تایم‌فریم‌های بالاتر با نیاز به نظارت کمتر تمرکز کن.",
            "برنامه‌ی معاملاتی واقع‌بینانه، با زندگی روزمره‌ت جور دربیاد، نه برعکس.",
        ],
    },
    {
        "topic": "چرا معامله‌گرهای حرفه‌ای تعداد معاملات روزانه رو محدود می‌کنن",
        "lines": [
            "تعداد زیاد معامله در روز، معمولاً نشونه‌ی دنبال‌کردن بازاره، نه داشتن ستاپ واقعی.",
            "محدود کردن تعداد معاملات، باعث می‌شه فقط به بهترین فرصت‌ها وارد بشی.",
            "هر معامله‌ی اضافه، هزینه‌ی اسپرد و استرس روانی اضافه هم داره.",
            "حرفه‌ای‌ها معمولاً یک سقف روزانه یا هفتگی برای تعداد معاملات تعیین می‌کنن.",
            "کیفیت ورود مهم‌تر از تعداد دفعاتیه که وارد بازار می‌شی.",
        ],
    },
    {
        "topic": "روانشناسی گله‌ای و حرکت‌های ناگهانی بازار طلا",
        "lines": [
            "خیلی از حرکت‌های ناگهانی طلا، نتیجه‌ی ورود همزمان جمع زیادی از معامله‌گرهاست، نه خبر جدید.",
            "وقتی همه یک‌طرفه فکر می‌کنن، بازار معمولاً آماده‌ی یک برگشت ناگهانیه.",
            "دنبال کردن کورکورانه‌ی جهت اکثریت، یکی از رایج‌ترین دلایل گیر افتادن تو قله‌ها و کف‌هاست.",
            "قبل از پیوستن به یک حرکت قوی، از خودت بپرس چرا این حرکت الان شروع شده.",
            "استقلال فکری تو تحلیل، در برابر روانشناسی گله‌ای بهترین محافظه.",
        ],
    },
    {
        "topic": "تفاوت ریسک معامله در بازار باز و بازار در حال بسته‌شدن",
        "lines": [
            "نزدیک به بسته شدن بازار، نقدینگی کمتر می‌شه و نوسان‌های کاذب بیشتر دیده می‌شه.",
            "باز شدن بازار معمولاً با حجم و جهت‌گیری قوی‌تری همراهه تا دقایق پایانی.",
            "معامله نزدیک به بسته‌شدن بازار، ریسک گپ قیمتی تا باز شدن بعدی رو هم اضافه می‌کنه.",
            "اسپردها معمولاً نزدیک به بسته‌شدن بازار بازتر می‌شن -- این رو تو هزینه‌ت حساب کن.",
            "اگه نمی‌تونی پوزیشن رو تا بازشدن دوباره زیر نظر بگیری، ریسک نگه‌داشتنش رو دوباره بسنج.",
        ],
    },
    {
        "topic": "چرا نباید همه‌ی سرمایه رو روی یک ستاپ معاملاتی قرار داد",
        "lines": [
            "حتی بهترین ستاپ هم می‌تونه گاهی جواب نده -- این بخشی از طبیعت بازاره.",
            "تمرکز کل سرمایه روی یک ستاپ، یعنی یک شکست می‌تونه کل حسابت رو تحت تاثیر بذاره.",
            "پخش ریسک بین چند ستاپ معتبر، نوسان کلی حسابت رو هم کمتر می‌کنه.",
            "هر ستاپ باید سهم مشخصی از ریسک کل داشته باشه، نه سهم نامحدود.",
            "تنوع تو ستاپ‌های معاملاتی، مثل تنوع تو دارایی‌ها از حساب محافظت می‌کنه.",
        ],
    },
]
