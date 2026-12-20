import feedparser

# 5 RSS feeds for Tech industry
FEEDS = [
    "https://techcrunch.com/feed/",
    "https://www.theverge.com/rss/index.xml",
    "https://www.wired.com/feed/rss",
    "https://www.engadget.com/rss.xml",
    "https://feeds.arstechnica.com/arstechnica/index"
]

print("📰 DAILY TECH TRENDS DIGEST")
print("=" * 40)

all_news = []

for url in FEEDS:
    feed = feedparser.parse(url)
    for entry in feed.entries[:2]:
        all_news.append({
            "title": entry.title,
            "link": entry.link,
            "source": feed.feed.get("title", url)
        })

# Take top 5
for i, news in enumerate(all_news[:5], 1):
    print(f"\n{i}. {news['title']}")
    print(f"   Source: {news['source']}")
      print(f"   💡 Post Idea: Share this trend as a reel / carousel: 'What this means for your brand in 2026?'")
