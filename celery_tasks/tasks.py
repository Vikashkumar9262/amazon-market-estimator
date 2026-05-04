from celery import shared_task
from scraper.bestseller_scraper import get_bestseller_products


@shared_task
def scrape_bestsellers_task(url):
    products = get_bestseller_products(url)
    return products
