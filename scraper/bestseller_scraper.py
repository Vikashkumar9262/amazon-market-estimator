from playwright.sync_api import sync_playwright


def get_bestseller_products(url, limit=10):
    products = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=60000)

        items = page.query_selector_all("div.p13n-sc-uncoverable-faceout")[:limit]

        for item in items:
            try:
                title = item.inner_text()
                link = item.query_selector("a").get_attribute("href")

                price_el = item.query_selector("span.a-price-whole")
                price = int(price_el.inner_text().replace(",", "")) if price_el else 0

                products.append({
                    "title": title,
                    "url": "https://www.amazon.in" + link,
                    "price": price
                })
            except:
                continue

        browser.close()

    return products