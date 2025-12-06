from django.core.management.base import BaseCommand
from pprint import pprint
from api.scraper import ProductParser
from api.models import Product


class Command(BaseCommand):
    help = 'Scrape product data and save to database'

    def add_arguments(self, parser):
        parser.add_argument(
            '--url',
            type=str,
            default="https://brain.com.ua/ukr/Mobilniy_telefon_Apple_iPhone_16_Pro_Max_256GB_Black_Titanium-p1145443.html",
            help='URL of the product to scrape'
        )

    def handle(self, *args, **options):
        url = options['url']
        
        self.stdout.write(self.style.WARNING(f'Starting scraping: {url}'))
        
        try:
            # Parse product data
            parser = ProductParser(url)
            product_data = parser.parse()
            
            # Print the scraped data
            self.stdout.write(self.style.SUCCESS('\n=== SCRAPED DATA ==='))
            pprint(product_data)
            
            # Save to database
            product = Product.objects.create(**product_data)
            
            self.stdout.write(self.style.SUCCESS(f'\n✓ Product saved successfully!'))
            self.stdout.write(self.style.SUCCESS(f'  ID: {product.id}'))
            self.stdout.write(self.style.SUCCESS(f'  Name: {product.full_name}'))
            self.stdout.write(self.style.SUCCESS(f'  Code: {product.product_code}'))
            self.stdout.write(self.style.SUCCESS(f'  Price: {product.price_regular}'))
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error: {str(e)}'))
            raise

