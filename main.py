#!/usr/bin/env python3
"""Main entry point for Amazon Seller Collector scraper."""
import asyncio
from scraper import Scraper

async def main():
    scraper = Scraper()
    try:
        data = await scraper.fetch('https://amazon.com')
        print(data)
    except Exception as error:
        print(f'Error: {error}')

if __name__ == '__main__':
    asyncio.run(main())