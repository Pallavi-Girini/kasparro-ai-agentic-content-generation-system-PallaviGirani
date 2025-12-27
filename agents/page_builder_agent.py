import json
from logic.content_blocks import ContentBlocks


class PageBuilderAgent:
    def __init__(self):
        self.blocks = ContentBlocks()

    def build_faq_page(self, product, questions):
        faq_items = []

        # We will use only first 5 questions for FAQ (requirement: min 5)
        for q in questions[:5]:
            item = {
                "question": q["q"],
                "answer": "Answer is generated using available product information only."
            }
            faq_items.append(item)

        faq_page = {
            "title": "FAQ",
            "items": faq_items
        }

        return faq_page

    def build_product_page(self, product):
        product_page = {
            "product_name": product["product_name"],
            "ingredients": product["ingredients"],
            "benefits": product["benefits"],
            "usage": product["usage"],
            "side_effects": product["side_effects"],
            "price": product["price"]
        }

        return product_page

    def build_comparison_page(self, productA):
        # fictional product B (simple + structured)
        productB = {
            "name": "RadiantSkin Serum",
            "ingredients": ["Vitamin C", "Aloe Extract"],
            "benefits": ["Brightening", "Hydration"],
            "price": "₹599"
        }

        comparison_page = {
            "productA": {
                "name": productA["product_name"],
                "ingredients": productA["ingredients"],
                "benefits": productA["benefits"],
                "price": productA["price"]
            },
            "productB": productB,
            "comparison_notes": "Comparison based only on listed ingredients and price."
        }

        return comparison_page

    def save_json(self, data, path):
        with open(path, "w") as file:
            json.dump(data, file, indent=4)
