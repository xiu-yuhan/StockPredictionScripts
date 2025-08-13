import requests
from bs4 import BeautifulSoup
import urllib.parse

def get_bing_news(ticker):
    query = f"{ticker} stock"
    encoded_query = urllib.parse.quote(query)
    url = f"https://www.bing.com/news/search?q={encoded_query}&form=QBNH"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = soup.select("div.news-card")
    news_list = []

    for article in articles[:10]:  # Get top 10
        title_tag = article.select_one("a.title")
        snippet_tag = article.select_one("div.snippet")
        source_tag = article.select_one("div.source")

        title = title_tag.text.strip() if title_tag else "No title"
        link = title_tag["href"] if title_tag else ""
        snippet = snippet_tag.text.strip() if snippet_tag else "No snippet available."
        source = source_tag.text.strip() if source_tag else "Unknown source"

        news_list.append({
            "title": title,
            "link": link,
            "snippet": snippet,
            "source": source
        })

    return news_list

def summarize_snippet(snippet):
    return snippet.split(".")[0] + "." if "." in snippet else snippet

def main():
    ticker = input("Enter stock ticker (e.g., AAPL): ").upper()
    news_items = get_bing_news(ticker)

    if not news_items:
        print("No news articles found. Try a different ticker.")
        return

    print(f"\n📰 Latest News for {ticker}:\n")
    for i, article in enumerate(news_items, 1):
        print(f"{i}. {article['title']} ({article['source']})")
        print(f"   🔗 {article['link']}")
        print(f"   📝 Summary: {summarize_snippet(article['snippet'])}\n")

if __name__ == "__main__":
    main()
