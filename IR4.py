import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
def simple_crawler(seed_url, max_pages=10):
    visited = set()  # To avoid visiting the same page twice
    to_visit = [seed_url]
    while to_visit and len(visited) < max_pages:
        url = to_visit.pop(0)
        if url in visited:
            continue
        try:
            response = requests.get(url, timeout=5)
            if response.status_code != 200:
                continue
            print(f"\n[+] Crawling: {url}")
            visited.add(url)
            soup = BeautifulSoup(response.text, "html.parser")
            for link in soup.find_all("a", href=True):
                absolute_url = urljoin(url, link["href"])  # convert relative → absolute
                if absolute_url not in visited and absolute_url.startswith("http"):
                    to_visit.append(absolute_url)
        except Exception as e:
            print(f"Failed to crawl {url} due to {e}")
    return visited

seed = "https://example.com"
crawled_pages = simple_crawler(seed, max_pages=5)
print("\nCrawled Pages:")
for page in crawled_pages:
    print(page)
