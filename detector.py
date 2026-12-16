"""Rule-based URL analysis. The URL is only read as text, never visited."""
import ipaddress
from urllib.parse import urlsplit

SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "goo.gl", "is.gd", "ow.ly", "cutt.ly"}
RISKY_TLDS = (".tk", ".ml", ".ga", ".cf", ".gq", ".xyz", ".top", ".zip", ".click")
KEYWORDS = ("login", "verify", "secure", "account", "update", "signin",
            "password", "bank", "confirm", "kyc", "reward", "free")
BRANDS = {
    "google": ("google.com", "google.co.in"),
    "paypal": ("paypal.com",),
    "amazon": ("amazon.com", "amazon.in"),
    "microsoft": ("microsoft.com",),
    "apple": ("apple.com",),
    "facebook": ("facebook.com",),
    "instagram": ("instagram.com",),
    "netflix": ("netflix.com",),
}

def under(host, domain):
    return host == domain or host.endswith("." + domain)

def is_ip(host):
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return False

def analyze(url, blocklist):
    full = url if "://" in url else "http://" + url
    parts = urlsplit(full)
    host = (parts.hostname or "").rstrip(".")
    port = parts.port  # raises ValueError if invalid
    if parts.scheme not in ("http", "https") or ("." not in host and ":" not in host) or " " in host:
        raise ValueError("invalid URL")

    score, reasons = 0, []
    def flag(condition, points, message):
        nonlocal score
        if condition:
            score += points
            reasons.append(message)

    ip = is_ip(host)
    flag(any(under(host, d) for d in blocklist), 100, "Domain is in the local phishing database")
    flag(ip, 35, "Uses an IP address instead of a domain name")
    flag("@" in parts.netloc, 30, "Contains '@', which hides the real destination")
    flag("xn--" in host or not host.isascii(), 30, "Look-alike (internationalised) characters in domain")
    for brand, official in BRANDS.items():
        flag(brand in host and not any(under(host, d) for d in official), 40,
             f"Mentions '{brand}' but is not a listed official domain")
    flag(parts.scheme == "http", 15, "Does not use HTTPS")
    flag(host in SHORTENERS, 25, "Shortened link hides the destination")
    flag(host.endswith(RISKY_TLDS), 20, "Domain ending often abused by scammers")
    flag(not ip and host.count(".") >= 4, 15, "Unusually many subdomains")
    flag(host.count("-") >= 2, 15, "Several hyphens in the domain")
    flag(len(url) > 75, 10, "Very long URL")
    flag(port not in (None, 80, 443), 15, "Non-standard port")
    found = [k for k in KEYWORDS if k in (host + parts.path + parts.query).lower()]
    flag(bool(found), min(10 * len(found), 30), "Sensitive words: " + ", ".join(found))

    score = min(score, 100)
    verdict = "Phishing" if score >= 60 else "Suspicious" if score >= 30 else "Safe"
    return {"url": url, "score": score, "verdict": verdict, "reasons": reasons}
