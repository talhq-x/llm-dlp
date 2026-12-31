sample_prompt = "Deploy the service with AWS key AKIA987654321 and token ghp_a1b2c3d4"

secret_patterns = {
    "sk-": "OpenAI / Stripe API Key",
    "AKIA": "AWS Access Key",
    "ghp_": "GitHub Token",
    "xoxb-": "Slack Bot Token",
    "AIza": "Google API Key",
}

found = False

for prefix, provider in secret_patterns.items():
    if prefix in sample_prompt:
        print("[ALERT] OWASP LLM02 -", provider, "detected:", prefix)
        found = True

if found == False :
    print("[OK] No sensitive data detected.")