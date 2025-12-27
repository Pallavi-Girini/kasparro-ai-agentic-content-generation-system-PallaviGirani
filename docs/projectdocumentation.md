Problem Statement:
Design a modular, multi-agent content generation system that takes a single structured product dataset and automatically produces machine-readable JSON pages. The system must support reusable logic blocks, page templates, and clear agent responsibilities without adding external data or domain knowledge.


Solution Overview:
The system reads one product dataset, processes it through multiple independent agents, uses reusable logic blocks and templates, and finally generates three JSON pages:
FAQ Page
Product Description Page
Comparison Page (GlowBoost vs a fictional Product B)
Each agent has a single responsibility. The output remains fully structured and JSON-based — not UI and not free text.


Scope & Assumptions:
Scope:
Use only the provided product data.
Generate structured content pages in JSON.
Follow agent-based modular architecture.
Include reusable content logic blocks and templates.

Assumptions:
No internet research or additional product facts.
JSON is the final deliverable (no UI, no website).
Fictional Product B is allowed but must remain structured and minimal.
Answers in FAQ may be generic when exact details are not present in data.


System Design

1️.Input Layer:
product_data.json
Contains the only allowed product dataset.

2️. Agents Layer:
Parser Agent
Reads product_data.json
Converts it into a clean internal model.
Question Generator Agent
Generates ≥ 15 categorized user questions.
Categories include informational, usage, safety, purchase, comparison.
Page Builder Agent
Uses templates + content blocks
Builds:
faq.json
product_page.json
comparison_page.json
Saves them in /output.

3️. Reusable Logic Blocks
Located in /logic/content_blocks.py.
Examples:
generate benefits block
extract usage block
extract side-effects block
compare product prices
These blocks apply rules without being tied to any specific agent.

4️. Template System
Templates define structure, not content.
faq_template.json
product_template.json
comparison_template.json
Each template ensures output remains consistent and machine readable.

5️. Automation / Flow
Parser Agent
      ↓
Internal Product Model
      ↓
Question Generator Agent
      ↓
Templates + Logic Blocks
      ↓
Page Builder Agent
      ↓
JSON Outputs (faq, product_page, comparison)


Final Outputs (all JSON)
output/faq.json
output/product_page.json
output/comparison_page.json
All pages are clean, structured, and generated automatically through agents.