# Structured Data Implementation Guide

A practical guide to planning, implementing, validating, and maintaining structured data on websites.

> Scope: Structured data helps describe page and entity information in a machine-readable format. Correct implementation does not guarantee rankings, indexing, rich results, or inclusion in search or AI-generated answers.

---

## 1. Understand What Structured Data Does

Structured data provides machine-readable information about content and entities on a webpage.

It can help systems understand information such as:

- Organizations
- People
- Articles
- Products
- Services
- Local businesses
- Websites
- Web pages
- Breadcrumbs
- Events
- Other supported entities

Structured data should describe information that is accurate and relevant to the page.

It should not be treated as a method for forcing a particular search result.

---

## 2. Start With the Page and Its Purpose

Before selecting a schema type, understand the page.

Record:

- Page URL
- Page type
- Primary purpose
- Main entity
- Supporting entities
- Visible information
- Author or organization
- Important dates
- Relevant relationships

For example:

```text
Page
│
├── Primary entity
│   └── Article
│
├── Author
│   └── Person
│
├── Publisher
│   └── Organization
│
└── Topic
    └── SEO


---

## 3. Structured Data Is Not an AI Citation Switch

Do not add a schema type, property, or fabricated entity solely because a third-party article claims it is required for AI Overviews, ChatGPT citations, or Copilot answers.

For Google generative AI Search features, Google states that no special schema.org markup is required. Structured data remains useful where it accurately describes visible page content and supports an applicable Search feature or other documented use.

Use this verification sequence:

1. Confirm the page type and whether a relevant Schema.org type exists.
2. Check the current Schema.org definition and the search platform's feature-specific documentation.
3. Ensure the markup accurately represents content users can access on the page.
4. Do not invent reviews, authors, prices, availability, qualifications, dates, or relationships.
5. Validate syntax and supported feature eligibility with the appropriate tool.
6. Review warnings in context; a recommended property is not necessarily required.
7. Re-test after template or content changes.

A Schema.org-valid graph is not automatically eligible for a Google rich result. Rich-result eligibility is not a guarantee that a feature will be displayed. Neither result guarantees AI citations.

### References

- [Google: AI Search optimization guide and structured-data myths](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [Google Search structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- [Schema.org documentation](https://schema.org/docs/documents.html)
- [Google Rich Results Test](https://search.google.com/test/rich-results)
