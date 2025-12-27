import json

class ParserAgent:
    def __init__(self, data_path):
        self.data_path = data_path

    def load_product_data(self):
        # Step 1: Open the JSON file
        with open(self.data_path, "r") as file:
            data = json.load(file)

        # Step 2: Convert into internal model (clean keys)
        product_model = {
            "product_name": data["name"],
            "concentration": data["concentration"],
            "skin_type": data["skin_type"],
            "ingredients": data["key_ingredients"],
            "benefits": data["benefits"],
            "usage": data["usage"],
            "side_effects": data["side_effects"],
            "price": data["price"]
        }

        return product_model
