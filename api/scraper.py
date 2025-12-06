import re
import decimal
import requests
from bs4 import BeautifulSoup


class ProductParser:
    def __init__(self, url):
        self.url = url

    def _text(self, node):
        text = node.get_text(strip=True) if node else None
        return text or None

    def _clean_price(self, text):
        if not text:
            return None

        digits = re.sub(r"[^\d.,]", "", text).replace(" ", "")
        if not digits:
            return None

        digits = digits.replace(",", ".")
        try:
            return decimal.Decimal(digits)
        except decimal.InvalidOperation:
            return None

    def _extract_review_count(self, soup):
        try:
            link = soup.find("a", class_="reviews-count")
            if not link:
                return None
            return int(link.find("span").get_text(strip=True))
        except (AttributeError, ValueError, TypeError):
            return None

    def _extract_photos(self, soup):
        try:
            photos = []

            for img in soup.select(".br-pr-slider img.br-main-img"):
                src = img.get("src")
                if src:
                    photos.append(src)

            for img in soup.select(".br-prs-f img"):
                src = img.get("src")
                if src and src not in photos:
                    photos.append(src)

            return photos or None
        except (AttributeError, TypeError):
            return None

    def _extract_characteristics(self, char_block):
        try:
            result = {}
            if not char_block:
                return None

            for item in char_block.select(".br-pr-chr-item"):
                section = self._text(item.find("h3"))
                
                wrapper = item.find("div")
                if not wrapper:
                    continue
                
                rows = wrapper.find_all("div", recursive=False)
                for row in rows:
                    spans = row.find_all("span", recursive=False)
                    if len(spans) != 2:
                        continue

                    key = self._text(spans[0])
                    val = self._text(spans[1])
                    if not key or not val:
                        continue

                    full_key = f"{section} - {key}" if section else key
                    result[full_key] = val

            return result or None
        except (AttributeError, TypeError):
            return None

    def _extract_following_value(self, container, label_text):
        try:
            if not container:
                return None

            label = container.find(
                lambda tag: tag.name in ["span", "div", "p", "h3"]
                and label_text.lower() in tag.get_text(strip=True).lower()
            )
            if not label:
                return None

            sibling = label.find_next_sibling(["span", "div"])
            return self._text(sibling)
        except (AttributeError, TypeError):
            return None

    def parse(self):
        resp = requests.get(self.url, headers={"User-Agent": "Mozilla/5.0"}, timeout=20)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        try:
            full_name = self._text(soup.find("h1", class_="main-title"))
        except (AttributeError, TypeError):
            full_name = None

        product_code = None
        try:
            code_block = soup.find("div", class_="product-code-num")
            if code_block:
                product_code = self._text(code_block.find("span", class_="br-pr-code-val"))
        except (AttributeError, TypeError):
            product_code = None

        price_regular = None
        try:
            price_block = soup.find("div", class_="br-pr-np")
            if price_block:
                price_regular = self._clean_price(
                    self._text(price_block.find("span"))
                )
        except (AttributeError, TypeError):
            price_regular = None

        try:
            review_count = self._extract_review_count(soup)
        except (AttributeError, TypeError):
            review_count = None

        try:
            photos = self._extract_photos(soup)
        except (AttributeError, TypeError):
            photos = None

        try:
            char_wrapper = soup.find("div", id="br-characteristics")
            characteristics = self._extract_characteristics(char_wrapper)
        except (AttributeError, TypeError):
            characteristics = None

        diagonal = None
        resolution = None
        if characteristics:
            diagonal = characteristics.get('Дисплей - Діагональ екрану')
            resolution = characteristics.get('Дисплей - Роздільна здатність екрану')

        try:
            color = full_name.split("GB ")[-1].split("(")[0].strip() if full_name and "GB" in full_name else None
        except (AttributeError, TypeError):
            color = None

        try:
            memory = self._text(soup.select_one(".series-item.series-characteristic.current a"))
        except (AttributeError, TypeError):
            memory = None

        try:
            manufacturer = None
            vendor_meta = soup.find("div", attrs={"data-vendor": True})
            if vendor_meta:
                manufacturer = vendor_meta.get("data-vendor")
        except (AttributeError, TypeError):
            manufacturer = None

        return {
            "url": self.url,
            "full_name": full_name,
            "product_code": product_code,
            "price_regular": price_regular,
            "price_discount": None,
            "color": color,
            "memory": memory,
            "manufacturer": manufacturer,
            "review_count": review_count,
            "photos": photos,
            "diagonal": diagonal,
            "resolution": resolution,
            "characteristics": characteristics,
        }
