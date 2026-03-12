# Static Ads

## Project Overview
Static advertising image generation project using Google's Gemini Imagen API (imagen-4.0-generate-001). Generates photorealistic ad images from text prompts.

## Tech Stack
- **Language:** Python 3
- **API:** Google Gemini Imagen (generativelanguage.googleapis.com)
- **Dependencies:** `requests` (HTTP), `base64` (decoding)

## Architecture
- Text prompt → Gemini Imagen API → base64 image response → decoded PNG output
- API key stored in `.env` as `GEMINI_API_KEY`

## Key Files
- `test_gemini.py` — Image generation script (Imagen API call + PNG output)
- `.env` — API key (never commit or share)
- `output.png` — Generated image output

## Working With This Project

### Running
```bash
python test_gemini.py
```

### Environment Setup
Requires `GEMINI_API_KEY` in `.env` file. Install deps with:
```bash
pip install requests
```

### Rules
- **Never expose or log API keys.** The `.env` file must stay out of version control.
- When generating ad images, always use descriptive, brand-safe prompts.
- Output images save to project root as PNG files.
- Keep API calls efficient — Imagen API has quota limits.

## Ad Generation Guidelines
- Prompts should be specific about composition, lighting, style, and subject.
- Use `sampleCount` parameter to control number of generated variants.
- Always validate API responses before decoding image data.
- Save outputs with descriptive filenames when generating multiple ads.
