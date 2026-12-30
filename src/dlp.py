sample_prompt = "Deploy the service with AWS key AKIA987654321 and token ghp_a1b2c3d4"

secret_prefixes = [
    "sk-",
    "AKIA",
    "ghp_",
    "xoxb-",
    "AIza",
]

found = False

for prefix in secret_prefixes:
    if prefix in sample_prompt:
        print("[ALERT] OWASP LLM02 - Possible secret key detected:", prefix)
        found = True

if found == False:
    print("[OK] No sensitive data detected.")