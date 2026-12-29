sample_prompt = "Please review this config. API key: sk-proj-849201"

if "sk-" in sample_prompt : 
    print("[ALERT] OWASP LLM02 - Possible OpenAI API key detected.")
else :
    print("[OK] No sensitive data detected.")