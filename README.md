# Cultural Pricing Communication Audit — Chapter 4 Alignment

This Streamlit app audits price communication on a URL against Hofstede-aligned patterns
derived from **Chapter 4** for Finland, France, Germany, Spain, and the United States.

Hypotheses reflected in scoring:
- H5 (LTO): investment/long-term vs. immediate/low-commitment framing.
- H4 (UAI): transparency and information density (certifications, returns, reviews, specs, secure, competitor comparison).
- H3 (PDI × collectivism): legitimacy of tiers/status vs. egalitarian fairness.
- H1/H2 (IDV): personalized/merit-based vs. group/social-proof framing.
- MAS and IVR: competitive/hedonic vs. collaborative/utilitarian tone.

Outputs:
- Single-URL audit with table, dimension lines, quick tags, and Chapter-4 narrative notes (CSV/PNG export).
- Two-site comparison (A/B) by market with overall bars and per-dimension lines (CSV/PNG export).

Run locally:
  pip install -r requirements.txt
  streamlit run app.py

Deploy on Streamlit Cloud:
  Push this repo to GitHub, choose app.py in Streamlit Cloud, and deploy.