from playwright.sync_api import sync_playwright
import pandas as pd

def scrape_books(max_pages=3):
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=False)
        page = browser.new_page()
        page.goto("https://books.toscrape.com")

        for page_num in range(1, max_pages + 1):
            print(f"Scraping page {page_num}...")
            books = page.locator("article.product_pod")
            for i in range(books.count()):
                item = books.nth(i)
                title = item.locator("h3 a").get_attribute("title")
                price = item.locator("p.price_color").inner_text()
                rating = item.locator("p.star-rating").get_attribute("class").replace("star-rating ", "")
                results.append({
                    "Title": title,
                    "Price": price,
                    "Rating": rating
                })

            next_btn = page.locator("li.next a")
            if next_btn.count() > 0 and page_num < max_pages:
                next_btn.click()
                page.wait_for_load_state("networkidle")
            else:
                break

        browser.close()

    df = pd.DataFrame(results)
    df.to_excel("scraped_books.xlsx", index=False)
    print(f"Done! Saved {len(results)} books across {max_pages} pages to scraped_books.xlsx")

if __name__ == "__main__":
    scrape_books(max_pages=3)