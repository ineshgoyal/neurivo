# Neurivo

An AI pipeline that studies top Instagram reels, writes an original Hinglish script about AI, renders a captioned vertical video with a voiceover, and sends it to Slack for a person to approve before it is published.

Built as two [Make](https://www.make.com) scenarios with Gemini agents.

```mermaid
flowchart LR
  A[Scrape top reels] --> B[Reel Analyzer]
  B --> C[Script Writer]
  C --> D[Stock clips]
  D --> E[Render video and voice]
  E --> F{Approve in Slack}
  F -->|Approve link| G[Publish to Instagram]
  F -->|Ignore| H[Not published]
```

## Status

| Part | State |
|---|---|
| Scenario A: create a reel and send it to Slack | Has completed full runs |
| Scenario B: publish the approved reel | Built, not yet run live |

A full run of Scenario A takes about 2 minutes, including a 90-second wait for the render.

## What it does

- **Learns from real reels.** Pulls recent reels from accounts you choose and ranks them by views and engagement.
- **Writes an original script.** 75 to 110 spoken words with a hook, value, example, payoff and call to action. The prompt forbids copied wording and invented statistics.
- **Explains visually.** Each reel includes a four-step animated diagram of the main idea.
- **Produces the video.** 1080×1920, stock footage, AI voiceover and word-highlighted captions.
- **Keeps a person in charge.** Scenario A never publishes. Only the approve link starts Scenario B.

## Tools

| Job | Tool |
|---|---|
| Orchestration | Make |
| Analysis and writing | Gemini 3.1 Flash Lite, through Make AI agents |
| Reel data | Apify Instagram Reel Scraper |
| Stock footage | Pixabay |
| Render and captions | Creatomate |
| Voice | ElevenLabs Multilingual v2, through Creatomate |
| Approval | Slack incoming webhook |
| Publishing | Instagram API |

## Quick start

You need Python 3.9+ and accounts for the tools above.

```bash
git clone https://github.com/ineshgoyal/neurivo.git
cd neurivo
cp .env.example .env        # then add your own keys
python3 scripts/configure.py
```

This writes ready-to-import blueprints to `build/`, which Git ignores. Import them into Make by following [docs/SETUP.md](docs/SETUP.md).

## Repository

```
blueprints/   the two Make scenarios, with placeholders for keys
prompts/      the two agent prompts, in readable form
scripts/      configure.py fills in keys, validate.py checks for leaks
docs/         setup guide
```

Read [ARCHITECTURE.md](ARCHITECTURE.md) for how each step works and its known limits.

## Roadmap

- [ ] Run Scenario B end to end on a live account
- [ ] Improve video quality by trying a generative video model in place of stock clips
- [ ] Poll for render status instead of waiting a fixed 90 seconds
- [ ] Protect the approve link with a signed, single-use token
- [ ] Feed Instagram Insights back into the Reel Analyzer

## License

[MIT](LICENSE)
