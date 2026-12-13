# Journal publishing

Only write an entry about a real, owner-approved event or subject. No placeholder news, private repo links, unpublished project names, customer details or unverified release claims. Use English public copy.

Create `_posts/YYYY-MM-DD-title.md` with front matter:

```yaml
---
title: "Approved title"
description: "Short factual summary"
categories: ["Development"]
---
```

Categories: Studio News, Releases, Development, Engineering. Default layout is journal-post; canonical path is /journal/:year/:month/:day/:title/. Include images only when approved, with meaningful alternative text. A category is an editorial label, not a store release. Build and validate links and metadata before publishing. There are no posts at the initial redesign; the Journal accurately displays an empty state.
