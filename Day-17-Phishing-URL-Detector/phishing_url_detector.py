
from urllib.parse import urlparse

url = input("Enter website URL: ").strip()

if not url.startswith(("http://", "https://")):
    url = "https://" + url

parsed = urlparse(url)
domain = parsed.netloc.lower()

score = 0
reasons = []

if "@" in url:
    score += 1
    reasons.append("Contains @ symbol")

if len(url) > 75:
    score += 1
    reasons.append("Unusually long URL")

if "-" in domain:
    score += 1
    reasons.append("Hyphen in domain")

if any(char.isdigit() for char in domain):
    score += 1
    reasons.append("Numbers in domain")

if parsed.scheme == "http":
    score += 1
    reasons.append("Does not use HTTPS")

print("\n--- URL Security Report ---")
print("URL:", url)
print("Risk Score:", score, "/ 5")

if score >= 3:
    print("Result: Suspicious URL")
elif score >= 1:
    print("Result: Potentially Risky URL")
else:
    print("Result: No basic warning signs found")

if reasons:
    print("\nWarning signs:")
    for reason in reasons:
        print("-", reason)
