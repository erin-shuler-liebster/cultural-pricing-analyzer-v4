import re, requests
from bs4 import BeautifulSoup

def fetch_text(url: str, timeout: int = 20) -> str:
    hdrs = {'User-Agent': 'Mozilla/5.0 (cultural-pricing-audit)'}
    r = requests.get(url, headers=hdrs, timeout=timeout)
    r.raise_for_status()
    # Prefer html5lib (in requirements). Fallback to built-in parser if needed.
    try:
        soup = BeautifulSoup(r.text, 'html5lib')
    except Exception:
        soup = BeautifulSoup(r.text, 'html.parser')
    for bad in soup(['script','style','noscript']):
        bad.decompose()
    text = soup.get_text(' ')
    text = re.sub(r'\s+', ' ', text).strip()
    return text[:300000]

def quick_tags(text: str) -> dict:
    t = text.lower()
    return {
        'has_annual': any(k in t for k in ['annual','yearly','per year','5-year','lifetime']),
        'has_monthly': any(k in t for k in ['monthly','per month']),
        'has_cancel_anytime': 'cancel anytime' in t,
        'has_urgency': any(k in t for k in ['limited time','24 hours only','today only','flash sale']),
        'has_certs': any(k in t for k in ['certified','iso','independently tested','audit','verification','certification']),
        'has_reviews': ('review' in t) or ('ratings' in t) or ('rated' in t),
        'has_returns': any(k in t for k in ['return policy','30-day returns','money-back','refund']),
        'has_secure': any(k in t for k in ['secure','ssl','encrypted','https']),
        'has_compare': any(k in t for k in ['compare','competitor','price match','price-match']),
        'has_specs': any(k in t for k in ['specification','specifications','datasheet','full specifications','tech specs','technical specifications']),
        'has_status_tiers': any(k in t for k in ['vip','executive','platinum','gold tier','status','professional tier','elite','distinguished']),
        'has_egal_terms': any(k in t for k in ['fair pricing','equal','same price','transparent for all','everyone','consistent pricing']),
        'has_personalized': any(k in t for k in ['personalized','for you','your plan','based on your','loyalty','member price']),
        'has_group': any(k in t for k in ['group','customers like you','popular in your area','join others','community','group rate']),
        'has_competitive': any(k in t for k in ['best price guaranteed','beat the competition','win','dominate','guaranteed','lowest price']),
        'has_collab': any(k in t for k in ['fair','collaborative','inclusive','quality first','well-being','together','transparent rates']),
        'has_hedonic': any(k in t for k in ['treat yourself','enjoy','delight','love','pleasure','fun','feel good']),
        'has_utilitarian': any(k in t for k in ['save over time','budget','utilitarian','practical','payback','total cost']),
    }
