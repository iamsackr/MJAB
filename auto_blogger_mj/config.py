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

# Full HD 16:9 Google Discover image dimensions (1200x675)
DISCOVER_IMAGE_WIDTH = 1200
DISCOVER_IMAGE_HEIGHT = 675

# Exact Blogger menu categories (every post gets "Blog" + one primary category)
MENU_CATEGORIES = [
    "India",
    "Finance",
    "Gold Silver",
    "Sarkari Yojana",
    "Jobs",
    "Education",
    "Auto",
    "Tech",
    "Cricket",
    "Entertainment",
    "Lifestyle",
    "Health",
    "Festival",
]

# Niche keywords used to filter Google Trends & score news items
NICHE_KEYWORDS = [
    "sona", "chandi", "gold", "silver", "petrol", "diesel", "upi", "bank", "fd", "epfo", "pf",
    "da hike", "8th pay", "pension", "rbi", "share", "sensex", "nifty", "sip", "loan",
    "sarkari", "yojana", "kisan", "pm kisan", "awas", "ladli behna", "ration card", "ayushman",
    "aadhaar", "pan card", "fastag", "lpg", "cylinder",
    "bike", "scooter", "car", "suv", "ev", "electric", "mileage", "tata", "maruti", "mahindra",
    "honda", "hero", "tvs", "ola", "ather", "royal enfield",
    "5g", "smartphone", "iphone", "samsung", "redmi", "xiaomi", "realme", "vivo", "oneplus",
    "jio", "airtel", "vi", "bsnl", "recharge", "whatsapp", "ai", "flipkart", "amazon", "cyber",
    "cricket", "ipl", "wpl", "match", "bcci", "virat", "kohli", "rohit", "dhoni", "bumrah", "gill",
    "bollywood", "film", "box office", "ott", "netflix", "prime", "jiohotstar", "bigg boss", "south",
    "rashifal", "horoscope", "ekadashi", "purnima", "grahan", "vastu", "festival", "health", "recipe",
    "naukri", "bharti", "exam", "result", "admit card", "board", "cbse", "up board", "ssc", "railway",
    "सोना", "चांदी", "सरकारी", "योजना", "नौकरी", "भर्ती", "परीक्षा", "रिजल्ट", "एडमिट कार्ड",
    "क्रिकेट", "बाइक", "कार", "स्कूटर", "फिल्म", "पेट्रोल", "किसान", "राशिफल", "मोबाइल", "रिचार्ज",
]

# Direct Hindi News & Niche RSS feeds (real publisher URLs with full readable source text)
DIRECT_TECH_RSS_FEEDS = [
    "https://www.aajtak.in/rssfeeds/?id=home",
    "https://ndtv.in/rss",
    "https://www.jagran.com/rss/news/national.xml",
    "https://www.amarujala.com/rss/breaking-news.xml",
    "https://hindi.news18.com/rss/india.xml",
    "https://www.abplive.com/home/feed",
    "https://www.livehindustan.com/rss/national.xml",
]

# Targeted Google News RSS feeds (Hindi India) covering all 8 high-reach Discover categories
GOOGLE_NEWS_RSS_FEEDS = [
    "https://news.google.com/rss/search?q=India+breaking+news+OR+bharat+khabar+OR+PM+Modi+OR+weather+alert&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=aaj+ka+sona+chandi+bhav+OR+gold+silver+rate+today+India&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=health+tips+hindi+OR+bimari+ilaj+OR+yoga+diet+tips&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=festival+date+muhurat+OR+ekadashi+purnima+holi+diwali+navratri+rashifal&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=sona+chandi+bhav+OR+EPFO+OR+DA+hike+OR+8th+pay+commission+OR+UPI+rule&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=PM+Kisan+OR+ladli+behna+OR+ration+card+OR+awas+yojana+OR+aadhaar+pan+rule&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=nayi+bike+launch+OR+electric+scooter+OR+budget+SUV+mileage+India&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=budget+5G+smartphone+India+OR+Jio+Airtel+BSNL+recharge+plan+OR+WhatsApp+feature&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=cricket+IPL+OR+Team+India+playing+XI+OR+Virat+Kohli+OR+Rohit+Sharma&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=Bollywood+box+office+OR+OTT+release+Netflix+Prime+OR+South+Hindi+dubbed+movie&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=aaj+ka+rashifal+OR+ekadashi+muhurat+OR+grahan+OR+health+tips+hindi&hl=hi&gl=IN&ceid=IN:hi",
    "https://news.google.com/rss/search?q=sarkari+naukri+OR+railway+SSC+bharti+OR+board+exam+result+admit+card&hl=hi&gl=IN&ceid=IN:hi",
]

# Google Trends daily RSS feeds (India)
GOOGLE_TRENDS_RSS_FEEDS = [
    "https://trends.google.com/trending/rss?geo=IN",
]

# Reddit hot/rising JSON feeds (optional extra signal)
REDDIT_JSON_FEEDS = [
    "https://www.reddit.com/r/IndiaTech/hot.json?limit=15",
    "https://www.reddit.com/r/CarsIndia/hot.json?limit=15",
    "https://www.reddit.com/r/Cricket/hot.json?limit=15",
]

# Internal category links on manthanjankari.com for natural internal linking
SOCIAL_KIT_TOOLS = {
    "general": [
        ("भारत और ताज़ा समाचार", f"{SITE_URL}/search/label/India"),
        ("फाइनेंस की ताज़ा खबरें", f"{SITE_URL}/search/label/Finance"),
        ("सोना-चांदी के ताज़ा भाव", f"{SITE_URL}/search/label/Gold%20Silver"),
        ("सरकारी योजना की जानकारी", f"{SITE_URL}/search/label/Sarkari%20Yojana"),
        ("सरकारी नौकरियां और भर्ती", f"{SITE_URL}/search/label/Jobs"),
        ("शिक्षा और बोर्ड रिजल्ट", f"{SITE_URL}/search/label/Education"),
        ("ऑटो और नई बाइक-कार अपडेट्स", f"{SITE_URL}/search/label/Auto"),
        ("टेक, 5G फोन और रिचार्ज प्लान", f"{SITE_URL}/search/label/Tech"),
        ("क्रिकेट और खेल अपडेट्स", f"{SITE_URL}/search/label/Cricket"),
        ("मनोरंजन, OTT और बॉलीवुड खबरें", f"{SITE_URL}/search/label/Entertainment"),
        ("लाइफस्टाइल खबरें", f"{SITE_URL}/search/label/Lifestyle"),
        ("हेल्थ और सेहत टिप्स", f"{SITE_URL}/search/label/Health"),
        ("त्योहार, पंचांग और राशिफल", f"{SITE_URL}/search/label/Festival"),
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
