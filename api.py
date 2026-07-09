import requests

BASE_URL = "https://world.openfoodfacts.org/api/v0/product/"


def get_product_by_barcode(barcode):
    url = f"{BASE_URL}{barcode}.json"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            if data.get("status") == 1:
                product = data["product"]

                return {
                    "product_name": product.get("product_name"),
                    "brand": product.get("brands"),
                    "ingredients": product.get("ingredients_text")
                }

    except Exception as e:
        print(e)

    return None