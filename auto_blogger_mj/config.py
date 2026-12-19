"""Configuration, niche feeds, internal tool URLs, and anti-AI-cliché rules."""

SITE_NAME = "Manthan Jankari"
SITE_URL = "https://www.manthanjankari.com"

# Gemini models (tried in order; gemini_client also auto-discovers available models on 404)
GEMINI_TEXT_MODEL = "gemini-3.8-flash"
GEMINI_TEXT_FALLBACKS = [
    "gemini-3.8-flash",
    "gemini-3.7-flash",
    "gemini-3.6-flash",
    "gemini-3.5-flash",
    "gemini-3.1-flash-lite",
    "gemini-flash-latest",
    "gemini-2.5-flash",
]
GEMINI_IMAGE_MODELS = [
    "gemini-2.5-flash-image",
    "gemini-3.1-flash-image",
]

# Full HD 16:9 Google Discover image dimensions (1920x1080)
DISCOVER_IMAGE_WIDTH = 1920
DISCOVER_IMAGE_HEIGHT = 1080

# Exact Blogger menu categories (every post gets "Blog" + one primary category)
MENU_CATEGORIES = [
    "Finance",
    "Sarkari Yojana",
    "Auto",
    "Cricket",
    "Lifestyle",
    "Entertainment",
]

# Niche keywords used to filter Google Trends & score news items
NICHE_KEYWORDS = [
    "sona", "chandi", "gold", "silver", "petrol", "diesel", "upi", "bank", "fd",
    "sarkari", "yojana", "naukri", "bharti", "exam", "result", "admit card",
    "railway", "ssc", "bike", "scooter", "car", "suv", "ev", "mileage",
    "cricket", "ipl", "wpl", "match", "bollywood", "film", "box office",
    "recipe", "festival", "health", "paisa", "salary", "kisan", "pm kisan",
    "सोना", "चांदी", "सरकारी", "योजना", "नौकरी", "भर्ती", "परीक्षा",
    "क्रिकेट", "बाइक", "फिल्म", "पेट्रोल", "किसान",
]

# Direct Tech, AI & Social RSS feeds (real publisher URLs with full readable source text)
DIRECT_TECH_RSS_FEEDS = [
    "https://www.aajtak.in/rssfeeds/?id=home",
    "https://ndtv.in/rss",
    "https://www.jagran.com/rss/news/national.xml",
    "https://www.amarujala.com/rss/breaking-news.xml",
    "https://hindi.news18.com/rss/india.xml",
    "https://www.abplive.com/home/feed",
]

# Targeted Google News RSS feeds (1h-2h fresh window) prioritizing social platforms, creator tips & latest tech
GOOGLE_NEWS_RSS_FEEDS = [
    "https://news.google.com/rss/search?q=sona+chandi+bhav+OR+petrol+diesel+bhav+OR+UPI+rule&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=sarkari+yojana+OR+sarkari+naukri+OR+railway+bharti+OR+SSC+exam&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=nayi+bike+launch+OR+electric+scooter+OR+budget+SUV+India&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=cricket+IPL+OR+Team+India+match&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=Bollywood+film+box+office+OR+OTT+release&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=PM+Kisan+OR+ladli+behna+OR+ration+card+OR+awas+yojana&hl=hi&gl=IN&ceid=IN:hi",
]

# Google Trends daily RSS feeds (filtered by NICHE_KEYWORDS)
GOOGLE_TRENDS_RSS_FEEDS = [
    "https://trends.google.com/trending/rss?geo=IN",
    "https://trends.google.com/trending/rss?geo=IN",
    "https://trends.google.com/trending/rss?geo=GB",
]

# Reddit hot/rising JSON feeds for creator pain points & trending discussions
REDDIT_JSON_FEEDS = [
    "https://www.reddit.com/r/youtubers/hot.json?limit=15",
    "https://www.reddit.com/r/NewTubers/hot.json?limit=15",
    "https://www.reddit.com/r/SocialMediaMarketing/hot.json?limit=15",
    "https://www.reddit.com/r/TikTok/hot.json?limit=15",
]

# Verified tool URLs on socialkittools.com for natural internal linking
SOCIAL_KIT_TOOLS = {
    "general": [
        ("फाइनेंस की ताज़ा खबरें", f"{SITE_URL}/search/label/Finance"),
        ("सरकारी योजना की जानकारी", f"{SITE_URL}/search/label/Sarkari%20Yojana"),
    ],
}

# Cliché AI phrases & detector-trigger words that must never appear in published articles
BANNED_AI_PHRASES = [
    "in today's fast-paced",
    "in today's digital",
    "in the ever-evolving",
    "delve into",
    "let's delve",
    "a testament to",
    "tapestry of",
    "game-changer",
    "game changer",
    "unlock the power",
    "unleash the power",
    "navigating the landscape",
    "whether you're a seasoned",
    "at the end of the day",
    "it's worth noting that",
    "it is worth noting",
    "in conclusion,",
    "to sum up,",
    "in summary,",
    "revolutionize the way",
    "elevate your",
    "take your .* to the next level",
    "buckle up",
    "without further ado",
    "dive right in",
    "moreover,",
    "furthermore,",
    "additionally,",
]
