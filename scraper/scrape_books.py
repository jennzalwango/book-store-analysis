
import asyncio
import pandas as pd

from urllib.parse import urljoin
from playwright.async_api import async_playwright


async def scrape_books():

    async with async_playwright() as p:

        browser = await p.chromium.launch(
            headless=False,
            slow_mo=200
        )

        page = await browser.new_page()

        # Open the bookstore homepage
        await page.goto(
            "https://books.toscrape.com/",
            wait_until="domcontentloaded"
        )

        books_data = []
        page_number = 1

        # Continue until there are no more pages
        while True:

            print(f"\nScraping page {page_number}...")

            # Wait for book listings
            await page.locator(
                "article.product_pod"
            ).first.wait_for(state="visible")

            book_cards = page.locator(
                "article.product_pod"
            )

            total_books = await book_cards.count()

            print(f"Books found: {total_books}")

            # Extract each book
            for i in range(total_books):

                book = book_cards.nth(i)

                title = await book.locator(
                    "h3 a"
                ).get_attribute("title")

                price = await book.locator(
                    ".price_color"
                ).inner_text()

                rating_class = await book.locator(
                    "p.star-rating"
                ).get_attribute("class")

                rating = rating_class.replace(
                    "star-rating", ""
                ).strip()

                availability = await book.locator(
                    ".availability"
                ).inner_text()

                relative_url = await book.locator(
                    "h3 a"
                ).get_attribute("href")

                product_url = urljoin(
                    page.url, relative_url
                )

                books_data.append({
                    "book_title": title,
                    "price": price,
                    "rating": rating,
                    "availability": availability.strip(),
                    "product_url": product_url,
                    "page_number": page_number
                })

            # Find the Next button
            next_button = page.locator(
                "li.next a"
            )

            # Stop when there are no more pages
            if await next_button.count() == 0:
                print("\nNo more pages found.")
                break

            # Get the next page URL
            next_url = await next_button.get_attribute(
                "href"
            )

            next_page_url = urljoin(
                page.url, next_url
            )

            # Navigate to the next page
            await page.goto(
                next_page_url,
                wait_until="domcontentloaded"
            )

            page_number += 1

        # Convert extracted records into a DataFrame
        df = pd.DataFrame(books_data)

        # Save all extracted records
        df.to_csv(
            "data/raw/all_books.csv",
            index=False
        )

        print("\n========== EXTRACTION SUMMARY ==========")
        print("Pages scraped:", page_number)
        print("Total books extracted:", len(df))
        print("Dataset shape:", df.shape)

        print("\nDataset preview:")
        print(df.head())

        input("\nPress ENTER to close the browser...")

        await browser.close()


asyncio.run(scrape_books())
