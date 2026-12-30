
import os
from dotenv import load_dotenv
from google import genai

# Load API key securely
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Read our existing business insights
with open("data/ai_business_insights.txt", "r") as file:
    business_data = file.read()

# Ask Gemini to analyse the business findings
prompt = f"""
You are an expert Business Intelligence Analyst.

Analyse the following actual business data:

{business_data}

IMPORTANT:
- Total business profit is different from category profit.
- Technology profit is 145454.95.
- Overall business profit is 286397.02.
- Do not confuse these figures.

Provide:

1. Overall business performance analysis.
2. Category-wise performance comparison.
3. Explanation of Furniture's low profitability.
4. Analysis of loss-making subcategories.
5. Five practical business recommendations.
6. Three priorities for management.

Use accurate figures from the report.
Do not invent statistics.
Use simple professional language.

Use accurate figures from the report.
Do not invent statistics.
Use simple professional language.

Clearly distinguish data-supported findings from possible explanations.
Do not present assumptions about shipping costs, discounts, or operational expenses as proven facts unless the supplied data supports them.

Technology has the highest profit among all three categories.
Do not misrank categories when comparing sales or profit.
Verify all numerical comparisons against the supplied report.

"""

# Generate AI insights
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

# Display results
print("\n===== GEMINI AI BUSINESS ANALYSIS =====\n")
print(response.text)

# Save AI-generated report
with open("data/gemini_ai_recommendations.txt", "w") as file:
    file.write(response.text)

print("\nGemini AI report saved successfully!")
