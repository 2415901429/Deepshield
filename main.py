import ipaddress
import re
from pathlib import Path
from urllib.parse import urlsplit

from fastapi import FastAPI
from pydantic import BaseModel

from ai import explain
from model import phishing_probability

app = FastAPI(title="DeepShield")

blocklist_file = Path(__file__).with_name("blocklist.txt")
BLOCKLIST = set()
if blocklist_file.exists():
    BLOCKLIST = set(blocklist_file.read_text(encoding="utf-8-sig").lower().split())

# Official sites (add only ones you have checked)
TRUSTED = {"google.com", "youtube.com", "github.com", "wikipedia.org",
           "microsoft.com", "apple.com", "amazon.com", "amazon.in",
           "flipkart.com", "paypal.com", "instagram.com", "facebook.com",
           "netflix.com", "linkedin.com", "chatgpt.com", "claude.ai"}

BRANDS = {"google", "paypal", "amazon", "flipkart", "instagram", "facebook",
          "netflix", "microsoft", "apple", "paytm", "sbi", "hdfc", "icici"}

BAIT = ["login", "verify", "secure", "update", "free", "prize", "reward",
        "gift", "winner", "kyc", "otp", "password"]


class ScanRequest(BaseModel):
    url: str
    ai: bool = True  # the extension sends False to skip AI advice


def matches(host, sites):
    # the site itself or any of its subdomains
    return any(host == site or host.endswith("." + site) for site in sites)


def red_flags(url):
    parts = urlsplit(url)
    host = parts.hostname or ""
    flags = []
    if parts.scheme == "http":
        flags.append("No HTTPS encryption")
    if "@" in parts.netloc:
        flags.append("Contains @, which can hide the real site")
    if "xn--" in host:
        flags.append("May use look-alike letters")
    if host.count(".") >= 4:
        flags.append("Too many subdomains")
    if host.endswith((".xyz", ".top", ".tk", ".click", ".zip")):
        flags.append("Domain ending often used in scams")
    if any(word in url.lower() for word in BAIT):
        flags.append("Uses bait words such as login or prize")
    try:
        ipaddress.ip_address(host)
        flags.append("Uses an IP address instead of a name")
    except ValueError:
        pass
    return flags


def uses_brand_name(host):
    cleaned = host.replace("0", "o").replace("1", "l")
    return any(piece in BRANDS for piece in re.split(r"[.\-]", cleaned))


@app.get("/")
def home():
    return {"message": "DeepShield backend is running"}


@app.post("/scan")
def scan(request: ScanRequest):
    url = request.url.strip()
    if "://" not in url:
        url = "https://" + url

    parts = urlsplit(url)
    host = (parts.hostname or "").rstrip(".")
    trusted = matches(host, TRUSTED)
    flags = red_flags(url)

    if matches(host, BLOCKLIST):
        verdict, score = "Malicious", 100
        flags.append("This site is on the blocklist")
    elif trusted and parts.scheme == "https" and "@" not in parts.netloc:
        verdict, score, flags = "Safe", 5, []
    else:
        ml = phishing_probability(url)
        fake_brand = not trusted and uses_brand_name(host)
        if fake_brand:
            flags.append("Uses a brand name but is not in the official list")

        score = max(round(ml * 100), min(40 + 15 * len(flags), 85) if flags else 0)

        if (fake_brand and len(flags) >= 2) or (ml >= 0.9 and len(flags) >= 2):
            verdict, score = "Malicious", max(score, 90)
        elif ml >= 0.5 or flags:
            verdict = "Suspicious"
        else:
            verdict = "Safe"

    return {"url": url, "verdict": verdict, "score": score, "flags": flags,
            "explanation": explain(url, verdict, score, flags) if request.ai else ""}
