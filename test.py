
# Sample code to perform a Google search and get the top result
# Required packages: requests, beautifulsoup4
# Install with: pip install requests beautifulsoup4

import requests
from bs4 import BeautifulSoup

def google_search(query):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
    }
    params = {"q": query}
    url = "https://www.google.com/search"
    response = requests.get(url, params=params, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    # Google search results are in <div class="g">
    for g in soup.find_all('div', class_='g'):
        link = g.find('a')
        if link and link['href']:
            title = g.find('h3')
            if title:
                return {'title': title.text, 'url': link['href']}
    return None

if __name__ == "__main__":
    query = "OpenAI"
    result = google_search(query)
    if result:
        print(f"Top result for '{query}':")
        print(f"Title: {result['title']}")
        print(f"URL: {result['url']}")
    else:
        print("No results found.")
