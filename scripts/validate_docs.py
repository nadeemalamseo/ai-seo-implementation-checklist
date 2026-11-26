#!/usr/bin/env python3
"""Dependency-free documentation integrity checks for this repository."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

def read(path):
    target = ROOT / path
    if not target.is_file():
        errors.append(f"Missing required file: {path}")
        return ""
    return target.read_text(encoding="utf-8")

readme = read("README.md")
checklist = read("checklist.md")
ai_search = read("ai-search.md")
measurement = read("measurement.md")
content = read("content-optimization.md")
structured = read("structured-data.md")
landing = read("index.html")
index_md = read("index.md")

sections = [
    "Website Access & Crawlability",
    "Indexing & Canonicalization",
    "XML Sitemap",
    "Site Architecture",
    "Search Intent & Content Planning",
    "Content Quality",
    "AI Search Readiness",
    "Structured Data",
    "Entity Optimization",
    "Internal Linking",
    "Images & Media",
    "Performance & Technical Experience",
    "Off-Page Authority",
    "Measurement",
    "Maintenance",
]
for number, heading in enumerate(sections, 1):
    if not re.search(rf"^#{{1,2}} {number}\. {re.escape(heading)}$", checklist, re.M):
        errors.append(f"Checklist section missing or misnumbered: {number}. {heading}")

for phrase in [
    "OAI-SearchBot", "GPTBot", "ChatGPT-User", "Google-Extended",
    "robots.txt", "user-agent strings alone", "llms.txt",
]:
    if phrase.lower() not in ai_search.lower() or phrase.lower() not in checklist.lower():
        errors.append(f"Platform controls guidance missing from AI guide or checklist: {phrase}")

for phrase in [
    "Generative AI performance report", "AI Performance report",
    "manual observation log", "citation is not a click",
]:
    if phrase.lower() not in measurement.lower():
        errors.append(f"AI measurement guidance missing: {phrase}")

for phrase in ["original value", "fact-check", "near-duplicate"]:
    if phrase.lower() not in content.lower():
        errors.append(f"Editorial quality guidance missing: {phrase}")

for phrase in ["not an AI citation switch", "visible page content", "no special schema.org markup"]:
    if phrase.lower() not in structured.lower():
        errors.append(f"Structured-data scope guidance missing: {phrase}")

latest_zip = "https://github.com/nadeemalamseo/ai-seo-implementation-checklist/archive/refs/heads/main.zip"
for path, text in [("README.md", readme), ("index.html", landing)]:
    if latest_zip not in text:
        errors.append(f"Latest main ZIP link missing from {path}")
if "archive/refs/tags/v0.1.0.zip" in readme or "archive/refs/tags/v0.1.0.zip" in landing:
    errors.append("Historical v0.1.0 ZIP is still presented as a current download")

for phrase in [
    '<link rel="canonical" href="https://nadeemalamseo.github.io/ai-seo-implementation-checklist/">',
    '<meta property="og:title"',
    '<meta name="twitter:card"',
    "<title>AI SEO Implementation Checklist | MarketLatch</title>",
]:
    if phrase not in landing:
        errors.append(f"Landing page metadata missing: {phrase}")

for path in ["ai-search.md", "measurement.md", "structured-data.md", "technical-seo.md"]:
    if path not in readme or path not in index_md:
        errors.append(f"Guide not linked from README and index.md: {path}")

if errors:
    print("Documentation validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print(f"Documentation validation passed: {len(sections)} checklist sections, platform controls, AI measurement, editorial guidance, structured-data scope, links, and metadata.")
