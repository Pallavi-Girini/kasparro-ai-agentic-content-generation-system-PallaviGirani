class QuestionGeneratorAgent:
    def __init__(self, product):
        self.product = product

    def generate_questions(self):
        questions = [
            # Informational
            {"category": "informational", "q": "What is this product used for?"},
            {"category": "informational", "q": f"What are the key ingredients in {self.product['product_name']}?"},
            {"category": "informational", "q": "What is the concentration of Vitamin C in this serum?"},

            # Usage
            {"category": "usage", "q": "How should I apply this serum?"},
            {"category": "usage", "q": "Can I use it daily?"},
            {"category": "usage", "q": "Should I apply it in the morning or night?"},

            # Safety
            {"category": "safety", "q": "Is it suitable for sensitive skin?"},
            {"category": "safety", "q": "Are there any side effects?"},
            {"category": "safety", "q": "Can I use it with other skincare products?"},

            # Skin type
            {"category": "skin_type", "q": "Which skin types can use this serum?"},
            {"category": "skin_type", "q": "Is it good for oily skin?"},

            # Purchase
            {"category": "purchase", "q": "What is the price of this serum?"},
            {"category": "purchase", "q": "Is the product worth the price?"},

            # Comparison
            {"category": "comparison", "q": "How does this serum compare with another Vitamin C serum?"},
            {"category": "comparison", "q": "What makes this serum different from Product B?"}
        ]

        return questions
