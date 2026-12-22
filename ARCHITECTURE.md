# Architecture

Neurivo is two separate Make scenarios joined by one human decision. Scenario A creates a reel and has no Instagram credentials. Scenario B holds the credentials and starts only when someone opens the approve link.

```mermaid
sequenceDiagram
  participant A as Scenario A
  participant G as Gemini agents
  participant C as Creatomate
  participant S as Slack
  participant P as Person
  participant B as Scenario B
  participant I as Instagram
  A->>A: Scrape reels with Apify
  A->>G: Analyse reels, then write script
  G-->>A: Script as JSON
  A->>A: Find 3 clips on Pixabay
  A->>C: Render video, voice and captions
  Note over A: Wait 90 seconds
  A->>C: Check render
  A->>S: Preview and approve link
  P->>B: Opens approve link (render_id)
  B->>C: Fetch render and caption
  B->>I: Create reel container
  Note over B: Wait 90 seconds
  B->>I: Publish
  B-->>P: Confirmation with media ID
```

## Scenario A: create a reel

| Step | What happens |
|---|---|
| Settings | Holds keys and the list of accounts to study |
| Scrape top reels | Apify returns up to 3 recent reels per account |
| Reel Analyzer | Scores the reels and recommends an original angle |
| Script Writer | Returns the script, caption, hashtags, diagram steps and 3 footage search terms |
| Parse script | Turns the reply into fields. A reply that isn't valid JSON stops the run |
| Escape steps | Make the hook, voiceover, caption and Slack text safe to place inside JSON |
| Find stock clip | Searches Pixabay once per scene, then joins the clips into one list |
| Render reel | Creatomate builds the video from the template below |
| Wait and check | Waits 90 seconds, then continues only if the status is `succeeded` |
| Send to Slack | Posts the hook, preview, caption and approve link |

### Video template

The visual length is `word_count / 2.5` seconds, split into three equal parts:

1. First stock clip with the hook
2. Animated four-step diagram, drawn over the second clip
3. Third stock clip

Captions are transcribed from the voiceover, so they follow the actual speech.

### Passing the caption along

Scenario A saves the caption in the render's `metadata`. Scenario B needs only the `render_id` to get both the video and its caption, so no database is needed.

## Scenario B: publish

1. A webhook receives `render_id` from the approve link.
2. The render is fetched, and the flow continues only if its status is `succeeded`.
3. Instagram creates a reel container from the video URL.
4. After 90 seconds, the container is published.
5. The browser shows the Instagram media ID.

## Design decisions

- **Two agents, not one.** Analysis and writing have different rules, so each prompt stays short and testable.
- **A fixed sequence, not an agent choosing tools.** An earlier prototype used a lead agent that called the others as tools. The current version runs the steps in a set order, which makes runs easier to predict and debug.
- **Approval by link.** Ignoring the Slack message rejects the reel. Link previews are turned off in the message so that Slack doesn't open the approve link by itself.

## Known limits

- **The approve link has no login.** Anyone with the link can publish that reel, and opening it twice may publish twice. Keep the Slack channel private.
- **Fixed waits.** A render that takes over 90 seconds ends the run with no Slack message.
- **Length is an estimate.** If the script's word count is wrong, the visuals and voice can end at different times.
- **Diagram text is not escaped.** The prompt asks for no quote marks there, because one would break the render request.
- **No AI label.** The publish request doesn't set one, so check Instagram's current rules for AI-generated content.
