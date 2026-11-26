# AI Search Implementation Guide

A practical guide to improving how websites communicate information to search systems and AI-powered answer experiences.

> Scope: This guide focuses on making website information accessible, understandable, well-structured, and useful for search and AI systems. These practices do not guarantee inclusion, rankings, citations, or visibility in any particular search or AI answer system.

---

## 1. Understand the Goal

AI search optimization should begin with information quality and accessibility rather than attempts to manipulate an AI system.

A useful implementation focuses on:

- Crawlable website content
- Clear page purpose
- Strong information architecture
- Direct answers to user questions
- Reliable factual information
- Clear entities and relationships
- Structured data where appropriate
- Strong internal linking
- Useful supporting evidence
- Consistent authorship and organization information
- Ongoing measurement

The objective is to make important information easier for both people and machines to understand.

---

## 2. Make Important Content Accessible

AI systems and search engines need access to the information they may evaluate.

Check:

- Important pages are publicly accessible
- Pages return appropriate HTTP status codes
- Important resources are not unintentionally blocked
- Robots.txt does not prevent necessary crawling
- Important content is available without unnecessary interaction
- Canonical URLs are correct
- XML sitemaps contain important indexable URLs
- Internal links lead to important resources
- JavaScript does not unintentionally hide essential information

Do not assume that a page is accessible simply because it works in a normal browser.

Technical accessibility should be tested separately.

---

## 3. Give Every Important Page a Clear Purpose

Each important page should have a recognizable primary purpose.

Examples:

- Guide
- Tutorial
- Comparison
- Product page
- Service page
- Reference page
- Documentation
- Checklist
- Research article
- Case study

Avoid creating pages that exist mainly to target variations of the same keyword without providing a distinct user benefit.

A clear page purpose helps users understand what the page provides and helps systems interpret its role within the website.

---

## 4. Write Answerable Content

Structure important content so that major questions can be answered clearly.

Useful patterns include:

### Direct answer

Provide a concise answer near the beginning of a relevant section.

### Explanation

Explain why the answer is correct and provide supporting context.

### Evidence

Where appropriate, provide sources, examples, documentation, data, or practical observations.

### Implementation

Explain what the reader should actually do.

### Limitations

Identify situations where the recommendation may not apply.

This structure is useful for people and can also make information easier for automated systems to interpret.

---

## 5. Organize Content Around Topics and Relationships

Do not treat every keyword as an isolated target.

Instead, organize related information into meaningful topic relationships.

For example:

```text
SEO
├── Technical SEO
│   ├── Crawlability
│   ├── Indexing
│   ├── Canonicalization
│   └── XML Sitemaps
│
├── Content Optimization
│   ├── Search Intent
│   ├── Content Structure
│   └── Semantic Relationships
│
├── Structured Data
│   ├── Organization
│   ├── Person
│   ├── Article
│   └── Product
│
└── AI Search
    ├── Answer Quality
    ├── Entity Clarity
    ├── Information Accessibility
    └── Measurement


---

## 6. Avoid Unsupported GEO Shortcuts

Do not present any of the following as universal ranking or citation requirements:

- Creating an `llms.txt` file or other AI-only text file
- Splitting every page into tiny chunks solely for AI systems
- Adding special schema markup claimed to guarantee AI citations
- Rewriting every paragraph into a rigid answer-first template
- Repeating query variations unnaturally
- Buying or manufacturing brand mentions to influence AI answers
- Publishing large volumes of near-duplicate pages for query variations

Google's current guidance says these tactics are not required for its generative AI Search features. Some other systems or tools may consume particular files or formats, but that is not evidence that Google uses them or that they improve visibility elsewhere. Use a format only when a named platform documents a concrete purpose for it.

A concise answer, descriptive heading, table, or FAQ can improve usability when it genuinely suits the reader's task. It is not a guaranteed AI citation technique. Choose page length and structure based on the subject and user need.

## 7. Understand Platform-Specific Access Controls

Do not treat "AI crawlers" as one interchangeable bot. Identify the platform, crawler, purpose, and control before changing robots.txt or firewall rules.

Examples of distinct purposes include:

| Platform / user agent | Documented purpose | Practical implication |
|---|---|---|
| Googlebot | Crawling for Google Search | Review ordinary Google Search crawl access and indexing controls |
| Google-Extended | Controls certain uses of content for Google's generative AI models; it is not a Search crawler | Do not confuse it with Googlebot or use it as a Search indexing control |
| OAI-SearchBot | Crawling for ChatGPT Search | Review separately if ChatGPT Search visibility is a business objective |
| GPTBot | Crawling content that may be used to train OpenAI foundation models | This is a separate choice from allowing OAI-SearchBot |
| ChatGPT-User | User-initiated page visits in ChatGPT experiences; not automatic web crawling for Search | Do not treat it as equivalent to OAI-SearchBot |
| Bingbot | Crawling for Bing search experiences | Review Bing's published crawler guidance and webmaster controls |

These examples are platform-specific, not a recommendation to allow every crawler. Decide based on content rights, privacy, contractual obligations, server capacity, business goals, and the provider's current documentation.

Before changing access rules:

1. Identify the exact user agent and its documented purpose.
2. Review the provider's current robots.txt and network guidance.
3. Check CDN, WAF, hosting, authentication, and rate-limit rules as well as robots.txt.
4. Test the intended behavior and inspect server logs.
5. Verify crawler identity using the provider's documented method or published IP ranges where available; user-agent strings alone can be spoofed.
6. Record the decision, owner, date, and reason.
7. Recheck after platform policy or crawler changes.

A robots.txt rule is a crawl instruction, not access security. Do not expose private or sensitive information on the assumption that disallowing a bot protects it.

## 8. Measure Each Search Surface With Its Own Evidence

Use the strongest available source for the specific platform:

- **Google Search generative AI:** use the Generative AI performance report in Search Console when available. The Search report covers impressions for supported Search AI features such as AI Overviews and AI Mode, with dimensions such as pages, countries, dates, and devices. It is not a conventional rank tracker and should not be treated as a complete prompt/citation log.
- **Bing / Microsoft Copilot:** use the AI Performance report in Bing Webmaster Tools where available. It reports citation/grounding activity across supported experiences. Citation counts are not clicks, rankings, or proof of traffic.
- **ChatGPT Search and other AI products:** use documented referral data, provider tools where offered, and a clearly labelled manual observation sample. Do not claim that a handful of prompts represents all users or all model responses.

Keep separate columns for: platform, measurement source, metric definition, reporting window, URL, market/language, prompt or query where genuinely available, observation date, and limitations.

## 9. Run a Reproducible Manual Visibility Sample

If manual prompt checks are useful to your business, define a repeatable sample instead of testing random prompts and reporting a visibility score.

Record:

- Platform and product surface
- Date, time zone, country, language, and device
- Exact prompt and any follow-up context
- Signed-in/personalization state when known
- Model or product version when disclosed
- Whether the brand/page was cited, mentioned without a citation, or absent
- Exact cited URL and the role it played in the answer
- Screenshot or archived evidence where permitted
- Sample size, selection method, and known limitations

Repeat the same sample over time, but expect results to vary with model updates, location, personalization, prompt wording, and live retrieval. A page not appearing in one answer is not proof that it is never used. A citation is an observation, not a ranking position or guaranteed business outcome.

## 10. Authoritative Platform References

- [Google: Optimizing your website for generative AI features in Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)
- [Google: Generative AI performance report in Search Console](https://support.google.com/webmasters/answer/16984139)
- [Google: Control how your content is used for generative AI](https://developers.google.com/search/docs/fundamentals/gen-ai-controls)
- [OpenAI: Overview of OpenAI crawlers](https://developers.openai.com/api/docs/bots)
- [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a)
- [Bing Webmaster Tools: AI Performance](https://www.bing.com/webmasters/help/ai-performance-9f8e7d6c)

Check the original provider documentation again before implementing access rules or reporting metrics; product behavior and controls can change.
