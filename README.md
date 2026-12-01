# B2B Podcast Spoken Sponsors & Promo Codes Sample Dataset

Sample of B2B SaaS, Tech, VC, and Finance podcast sponsors extracted directly from spoken podcast ad reads (pre-roll, mid-roll, post-roll) with exact timestamps and promo codes.

This repository contains a **75-row sample** (`data/sample.csv`, `data/sample.parquet`, `data/sample.jsonl`) from the live production database (**4,754 records** as of 2026-12-01).

**Full live API and MCP Server on Apify:** [https://apify.com/mellowbot/b2b-podcast-sponsor-audio-intel](https://apify.com/mellowbot/b2b-podcast-sponsor-audio-intel) ($10 / 1,000 records)

## Common Use Cases

- Track which B2B SaaS brands actively buy podcast sponsorships and which shows they run on
- Monitor competitor promo codes plus landing domains and spoken ad copy across B2B shows
- Identify podcasts with recurring enterprise software advertisers for media buying

## Schema (12 columns in sample)

`podcast_title`, `feed_category`, `episode_title`, `published_at`, `duration_sec`, `extraction_source`, `sponsor_brand`, `sponsor_domain`, `promo_code`, `ad_placement`, `timestamp_sec`, `confidence`

See `schema/record.schema.json` (JSON Schema Draft-07) and `examples/models.py` for typed Python bindings.

## Sample Preview (first 5 rows)

| podcast_title | feed_category | episode_title | published_at | duration_sec | extraction_source |
| --- | --- | --- | --- | --- | --- |
| Odd Lots | Finance & Earnings | Louis-Vincent Gave on the New State of US-C... | 2026-11-30T09:00:00Z | 3705 | audio_whisper_llm |
| Odd Lots | Finance & Earnings | Louis-Vincent Gave on the New State of US-C... | 2026-11-30T09:00:00Z | 3705 | audio_whisper_llm |
| Odd Lots | Finance & Earnings | Louis-Vincent Gave on the New State of US-C... | 2026-11-30T09:00:00Z | 3705 | audio_whisper_llm |
| Odd Lots | Finance & Earnings | Louis-Vincent Gave on the New State of US-C... | 2026-11-30T09:00:00Z | 3705 | audio_whisper_llm |
| Odd Lots | Finance & Earnings | Louis-Vincent Gave on the New State of US-C... | 2026-11-30T09:00:00Z | 3705 | audio_whisper_llm |

## Query the Sample Locally with DuckDB

```sql
SELECT * FROM 'data/sample.parquet' LIMIT 10;
```

## Query the Full Live Dataset via Apify Standby HTTP or MCP

Connect any OAuth MCP client (Claude Desktop or ChatGPT) to `https://mcp.apify.com?tools=mellowbot/b2b-podcast-sponsor-audio-intel` or call the immutable Actor Standby endpoint directly:

```bash
curl -X POST "https://BAa78tZeq00qbqztu.apify.actor/query" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"category": "B2B SaaS", "onlySponsored": true, "maxItems": 25}'
```

### Streamable HTTP MCP Tool Call (`query_b2b_podcast_sponsors`)

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "query_b2b_podcast_sponsors",
    "arguments": {
  "category": "B2B SaaS",
  "onlySponsored": true,
  "maxItems": 25
}
  }
}
```

## Included Code Artifacts & Automation Templates

- `server.json` (Official MCP Registry manifest using immutable Actor ID URL)
- `schema/record.schema.json` (JSON Schema Draft-07 record contract)
- `examples/models.py` (typed Python loader for CSV samples)
- `examples/load_pandas.py` (Pandas Parquet loader)
- `examples/clay_byok.json` (Clay HTTP API enrichment config under 200 KB)
- `workflows/n8n_mcp_workflow.json` (ready to import into n8n)
- `workflows/make_http_blueprint.json` (ready to import into Make.com)

## Access the Full Dataset

- Apify Store Actor & Interactive Input UI: https://apify.com/mellowbot/b2b-podcast-sponsor-audio-intel
- Apify LLM Markdown Spec (for Clay Sculptor / agents): https://apify.com/mellowbot/b2b-podcast-sponsor-audio-intel.md
- Apify MCP Server Registry: https://mcp.apify.com?tools=mellowbot/b2b-podcast-sponsor-audio-intel
