# Raid log page

What the page shows and how it looks. The numbers behind it are made elsewhere, by fixed rules, every day.

| File | What it is | Who changes it |
|---|---|---|
| [`layout.json`](layout.json) | titles, texts, order, sizes, colors, charts | **you** |
| [`flags/open/`](flags/open/) | what should count something else, and everything new | **you** |
| [`plan.md`](plan.md) | where it stands, what comes next, open questions | both sides, add only |
| [`elements.md`](elements.md) | everything the page can show, and what it counts | the data side |
| `tools/` | small helpers for Claude | the data side |

## Change something with Claude, in the browser

**In a normal chat.** Paste this:

```
Read https://raw.githubusercontent.com/TemporaryExistence/raid-logs-page/main/CLAUDE.md and work with me by it.
```

Claude answers with a link for each change. Click it, GitHub opens with everything filled in, press **Commit changes**.

**On [claude.ai/code](https://claude.ai/code)**, also in the browser, nothing to install: under the message box click **Start from scratch** and pick **raid-logs-page**. There Claude saves the changes itself.
