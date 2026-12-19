from flask import Flask, render_template, request
from urllib.parse import urlparse
import re
import ipaddress

app = Flask(__name__)

SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly",
    "is.gd", "buff.ly", "cutt.ly", "rb.gy"
}
SUSPICIOUS_WORDS = {
    "login", "verify", "update", "secure", "account", "banking",
    "confirm", "password", "wallet", "signin", "free", "bonus"
}

def analyze_url(raw_url):
    """Return an educational heuristic assessment; this is not a guarantee."""
    url = raw_url.strip()
    if not url:
        return {"error": "Please enter a website URL."}

    if not re.match(r"^https?://", url, re.I):
        url = "http://" + url

    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    if not host:
        return {"error": "The URL format looks invalid. Please check it and try again."}

    score = 0
    reasons = []

    if parsed.scheme.lower() != "https":
        score += 1
        reasons.append("The URL does not use HTTPS.")

    try:
        ipaddress.ip_address(host)
        score += 2
        reasons.append("The website uses an IP address instead of a normal domain name.")
    except ValueError:
        pass

    if host in SHORTENERS:
        score += 2
        reasons.append("The URL uses a link-shortening service, which hides the final destination.")

    if len(url) > 75:
        score += 1
        reasons.append("The URL is unusually long.")

    if "@" in url:
        score += 2
        reasons.append("The URL contains '@', which can be used to disguise the destination.")

    if host.count("-") >= 2:
        score += 1
        reasons.append("The domain contains multiple hyphens.")

    if host.count(".") >= 4:
        score += 1
        reasons.append("The domain contains an unusually high number of subdomains.")

    lowered = url.lower()
    found_words = sorted(word for word in SUSPICIOUS_WORDS if word in lowered)
    if found_words:
        score += min(2, len(found_words))
        reasons.append("The URL contains attention-grabbing or account-related words: " + ", ".join(found_words) + ".")

    if score >= 4:
        verdict = "Potentially Suspicious"
        level = "high"
        summary = "This URL has several warning signs. Avoid entering personal information unless you independently verify the website."
    elif score >= 2:
        verdict = "Use Caution"
        level = "medium"
        summary = "Some warning signs were found. Check the website address carefully before interacting with it."
    else:
        verdict = "No Major Warning Signs Found"
        level = "low"
        summary = "The simple checks did not find major warning signs. This does not prove that the website is safe."

    if not reasons:
        reasons.append("No warning signs from this project's basic URL checks were detected.")

    return {
        "url": url,
        "verdict": verdict,
        "level": level,
        "score": score,
        "reasons": reasons,
        "summary": summary
    }

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        result = analyze_url(request.form.get("url", ""))
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
