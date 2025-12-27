from agents.parser_agent import ParserAgent
from agents.question_agent import QuestionGeneratorAgent
from agents.page_builder_agent import PageBuilderAgent

# 1. Parse product data
parser = ParserAgent("product_data.json")
product = parser.load_product_data()

# 2. Generate questions
question_agent = QuestionGeneratorAgent(product)
questions = question_agent.generate_questions()

# 3. Build pages
builder = PageBuilderAgent()

faq_page = builder.build_faq_page(product, questions)
product_page = builder.build_product_page(product)
comparison_page = builder.build_comparison_page(product)

# 4. Save output
builder.save_json(faq_page, "output/faq.json")
builder.save_json(product_page, "output/product_page.json")
builder.save_json(comparison_page, "output/comparison_page.json")

print("All pages generated successfully!")
