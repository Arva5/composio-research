import os
import json
import time
from google import genai

# --- Setup ---
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# --- Step 1: your list of 100 apps (start with 3 for testing) ---
apps = [
    "Salesforce", "HubSpot", "Pipedrive", "Attio", "Twenty", "Podio", "Zoho CRM", "Close", "Copper", "DealCloud",
    "Zendesk", "Intercom", "Freshdesk", "Front", "Pylon", "LiveAgent", "Plain", "Help Scout", "Gorgias", "Gladly",
    "Slack", "Twilio", "Zoho Cliq", "Lark", "Pumble", "Discord", "Telegram", "WhatsApp Business", "Aircall", "Vonage",
    "Google Ads", "Meta Ads", "LinkedIn Ads", "GoHighLevel", "Mailchimp", "Klaviyo", "systeme.io", "Pinterest", "Threads", "SendGrid",
    "Shopify", "WooCommerce", "BigCommerce", "Salesforce Commerce Cloud", "Magento", "Squarespace", "Ecwid", "Gumroad", "Amazon Selling Partner", "fanbasis",
    "DataForSEO", "SE Ranking", "Ahrefs", "MrScraper", "Apify", "Firecrawl", "Bright Data", "Sherlock", "Waterfall.io", "Clay",
    "GitHub", "Vercel", "Netlify", "Cloudflare", "Supabase", "Neo4j", "Snowflake", "MongoDB Atlas", "Datadog", "Sentry",
    "Notion", "Airtable", "Linear", "Jira", "Asana", "Monday.com", "ClickUp", "Coda", "Smartsheet", "Harvest",
    "Stripe", "Plaid", "Binance", "Paygent Connect", "iPayX", "QuickBooks", "Xero", "Brex", "Ramp", "PitchBook",
    "NotebookLM", "Otter AI", "Fathom", "Consensus", "Reducto", "Devin", "higgsfield", "Mermaid CLI", "YouTube Transcript", "Grain"
]

# --- Step 2: load existing results (so we don't lose progress) ---
if os.path.exists("results.json"):
    with open("results.json", "r") as f:
        content = f.read().strip()
        results = json.loads(content) if content else {}
else:
    results = {}

# --- Step 3: research each app ---
for app in apps:
    if app in results:
        print(f"Skipping {app}, already done.")
        continue

    prompt = f"""
    Research the app "{app}" as a developer/API integration target.
    Return ONLY valid JSON with these fields:
    category, one_line_description, auth_method, self_serve_or_gated,
    api_surface, mcp_exists, buildability_verdict, blocker, evidence_url
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )
        text = response.text.strip()
        # Clean up if Gemini wraps in ```json
        if text.startswith("```"):
            text = text.strip("`").replace("json", "", 1).strip()
        data = json.loads(text)
        results[app] = data
        print(f"Done: {app}")
    except Exception as e:
        print(f"Failed: {app} -> {e}")

    # Save progress after every app
    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)

    time.sleep(10)  # avoid hitting rate limits

print("Finished this batch.")