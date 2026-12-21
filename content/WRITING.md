# Writing guide: Parts Bench

Voice: practical shop-floor advice from people who recondition used cars in North Jersey. Name trade-offs, give "what we buy" guidance by tier, and tell readers when to leave a job to a pro. Owner's manual always wins. Mention North Jersey conditions (winters, road salt, potholes, stop-and-go traffic) where relevant. Don't name specific local businesses as recommendations.
Categories: sourcing, salvage, oil, maintenance, wear, diy, models.
Model guides: oil spec and capacity table, known problems by engine, a wear-parts table, maintenance at a glance. Verify specs with a web search.

## How to add a post

1. Pick the next unwritten rows in `content/calendar.csv` (date, slug, cat, title). Keep the slug, date and category exactly as listed. The title can be polished.
2. Create `content/posts/<slug>.md` with front matter:

```
---
title: ...
short: (2-5 word label for breadcrumbs and lists)
desc: (150-160 characters, for search results)
lede: (1-2 sentences shown under the headline)
date: YYYY-MM-DD   (from the calendar)
cat: (from the calendar)
photo: (optional, a file name from content/photos without .jpg)
photo_alt: (required if photo is set; describe the car and say it's on the lot at Exoticar Auto Group in Paterson)
---
```

3. Body in Markdown: open with a `:::tldr` block of 3-5 bullets, then `##` sections. Use tables for numbers. `:::tip` and `:::warn` blocks for asides. Aim for 800-1,400 words.
4. Link 2-5 related posts with `[text](post:slug)` using slugs from the calendar. Links to posts not yet live render as plain text automatically.
5. Run `python3 src/build.py --date <post date>` and fix any error, then `python3 src/build.py` (today) before committing, so only live posts are built. Commit and push to main.

## Rules that protect the main dealership site

- These sites exist to be genuinely useful. Original writing only; never copy or lightly reword other sites.
- Links to exoticarag.com: only through a `::dealer Heading` line (the labeled publisher box), and in at most about 1 of every 3 posts, only where it fits naturally (shopping, financing, replacing a car). Never put dealer links in body text, and never use keyword-stuffed anchor text.
- Never link to the other topic sites or to Nj-car-guide. No cross-linking network.
- Use a dealer photo (content/photos) in roughly 1 of every 4-5 posts, only where the car fits the topic.
- Facts: verify anything that changes (rates, fees, laws, prices) with a web search and cite the source and month at the end in italics. Never invent statistics, quotes, or reviews. Don't claim first-hand experience with a specific customer or car.
- Plain, friendly, direct voice. Short sentences. No hype, no "in today's fast-paced world" filler.
