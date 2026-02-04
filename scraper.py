import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://bu.ac.bd/"  # je website scrape korte chao

# Website fetch koro
try:
    response = requests.get(url)
    response.raise_for_status()  # jodi fail hoy, exception dibe
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
    exit()

# BeautifulSoup er maddhome HTML parse koro
soup = BeautifulSoup(response.text, "html.parser")

# Full HTML ke string e convert koro
html_string = str(soup.prettify())  # prettify() = readable HTML

# HTML file save koro
with open("scraped_page.html", "w", encoding="utf-8") as f:
    f.write(html_string)

print("Scraped page saved as 'scraped_page.html'")
