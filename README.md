# Veo 3.1 Audio Integration

Minimal Python script to generate videos with synchronized audio using Google AI Studio's Veo 3.1 model.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

**Note:** This uses the `google-genai` package (not `google-generativeai`) which is required for video generation.

2. Set API key (choose one method):

**Option A: Environment variable**
```bash
export GOOGLE_API_KEY='your-api-key-here'
```

**Option B: .env file**
Create a `.env` file in the project directory:
```
GOOGLE_API_KEY=your-api-key-here
```

Or enter it when prompted.

## Usage

```bash
python veo.py
```

Select an example prompt (1-5) or enter 'c' for a custom prompt.

## Example Prompts

The script includes 5 example prompts covering different styles:
- Corporate/retro aesthetic
- Action/urban scene
- Cinematic/narrative
- Modern city walk
- Product showcase


