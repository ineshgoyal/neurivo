# Setup

## 1. Collect your keys

Copy `.env.example` to `.env` and fill it in.

| Variable | Where it comes from |
|---|---|
| `COMPETITOR_HANDLES` | Public Instagram usernames to study, separated by commas |
| `APIFY_TOKEN` | Apify account settings |
| `PIXABAY_API_KEY` | Pixabay API page, when signed in |
| `CREATOMATE_API_KEY` | Creatomate project settings |
| `ELEVENLABS_VOICE_ID` | ElevenLabs voice library |
| `SLACK_WEBHOOK_URL` | A Slack app with incoming webhooks turned on |
| `APPROVE_WEBHOOK_URL` | Created by Make in step 3. Leave it empty for now |
| `INSTAGRAM_ACCOUNT_ID` | Meta developer app, for a professional account |
| `META_ACCESS_TOKEN` | The same app, with permission to publish content |

Also connect your ElevenLabs account inside Creatomate, since Creatomate makes the voiceover.

## 2. Build the blueprints

```bash
python3 scripts/configure.py
```

It lists any value that is still missing. The files in `build/` contain your real keys, so never share or commit them.

## 3. Import Scenario B

1. In Make, create a scenario and import `build/b-publish-reel.json`.
2. Open the first module, create a webhook and copy its address.
3. Put the address in `.env` as `APPROVE_WEBHOOK_URL`, then run `configure.py` again.

## 4. Import Scenario A

1. Create another scenario and import `build/a-create-reel.json`.
2. In both agent modules, choose or create your Gemini connection.
3. **Set the schedule before you switch it on.** Choose something like once a day. A short interval such as 15 minutes would use up paid credits quickly.

## 5. Test

1. Run Scenario A once and check that the preview arrives in Slack.
2. Switch on Scenario B.
3. Open the approve link. **This publishes to the connected Instagram account**, so use a test account first.

## Common problems

| Problem | Likely cause |
|---|---|
| 401 Unauthorized | A key is wrong or missing in the settings module |
| 429 Too Many Requests | A service's rate limit. Wait, then run again |
| Source is not valid JSON | The Script Writer's reply was malformed. Run again |
| Agent took too long | Raise the timeout in the agent module |
| Run succeeds but nothing reaches Slack | The render failed or needed over 90 seconds. Look at the "Check render" step |
