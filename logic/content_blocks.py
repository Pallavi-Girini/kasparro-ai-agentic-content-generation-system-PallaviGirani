class ContentBlocks:

    def generate_benefits_block(self, product):
        return {
            "benefits": product["benefits"]
        }

    def extract_usage_block(self, product):
        return {
            "how_to_use": product["usage"]
        }

    def extract_side_effects_block(self, product):
        return {
            "side_effects": product["side_effects"]
        }

    def compare_products_block(self, productA, productB):
        return {
            "productA_price": productA["price"],
            "productB_price": productB["price"],
            "price_difference_note": "Comparison is based only on listed price."
        }
