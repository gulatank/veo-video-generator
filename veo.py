import os
import time
from google import genai
from google.genai import types

# Load .env file if it exists
if os.path.exists('.env'):
    with open('.env', 'r') as f:
        for line in f:
            if line.startswith('GOOGLE_API_KEY='):
                os.environ['GOOGLE_API_KEY'] = line.split('=', 1)[1].strip().strip('"').strip("'")
                break

# Load API key from environment variable
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
if GOOGLE_API_KEY:
    print("✓ Using GOOGLE_API_KEY from environment variable")
else:
    print("⚠ GOOGLE_API_KEY not found in environment")
    GOOGLE_API_KEY = input("Enter your Google AI Studio API key: ")

# Initialize client
client = genai.Client(api_key=GOOGLE_API_KEY)

# Example prompts
PROMPTS = [
    "Medium shot, a tired corporate worker, rubbing his temples in exhaustion, in front of a bulky 1980s computer in a cluttered office late at night. The scene is lit by the harsh fluorescent overhead lights and the green glow of the monochrome monitor. Retro aesthetic, shot as if on 1980s color film, slightly grainy. Dialogue: 'I can't keep up with this workload.' SFX: Clock ticking loudly. Ambience: Distant office chatter.",
    "A cyclist skids to a stop at a crosswalk; water spray arcs in slow motion. Ambience: distant city traffic. SFX: bike brakes squeal exactly as the front wheel stops. Dialogue: none. Music: tense, pulsing synth pad.",
    "A weathered sea captain with a thick grey beard and blue knitted hat stands at a ship's railing, gesturing toward stormy ocean waves. Cinematic close-up with slow dolly-in. Golden hour lighting. He says: 'The ocean teaches you respect, one wave at a time.' Audio: ocean waves crashing, wind, no background music.",
    "A woman in her 30s wearing a blue blazer walks confidently down a modern city sidewalk at golden hour. Camera follows from slightly behind at medium distance. Ambient street sounds with distant traffic. Warm color grading with soft shadows.",
    "Premium smartwatch rotates elegantly on a glass surface in a minimalist studio. 360-degree camera movement. Clean, bright lighting. Professional female voice-over highlights key features. Audio: soft corporate music, clear narration."
]

def generate_video(prompt, model_name='veo-3.1-fast-generate-preview'):
    """Generate video using veo model"""
    try:
        print(f"Starting video generation with {model_name}...")
        
        # Start video generation
        operation = client.models.generate_videos(
            model=model_name,
            prompt=prompt,
            config=types.GenerateVideosConfig(
                durationSeconds=8,  # 4, 6, or 8 seconds
                resolution="1080p",  # 720p or 1080p
                aspectRatio="16:9",  # 16:9 or 9:16
            ),
        )
        
        print("Video generation started. Polling for completion...")
        
        # Poll for completion
        while not operation.done:
            print(".", end="", flush=True)
            time.sleep(10)
            operation = client.operations.get(operation)
        
        print("\n✓ Video generation complete!")
        
        # Download the generated video
        if operation.result and operation.result.generated_videos:
            generated_video = operation.result.generated_videos[0]
            
            os.makedirs('output', exist_ok=True)
            output_file = f"output/video_{int(time.time())}.mp4"
            
            # Download and save video
            video_data = client.files.download(file=generated_video.video)
            with open(output_file, 'wb') as f:
                f.write(video_data)
            
            print(f"✓ Video saved to {output_file}")
            return output_file
        else:
            print("✗ No video generated in response")
            return None
            
    except Exception as e:
        print(f"✗ Error: {e}")
        return None

if __name__ == "__main__":
    print("Veo 3.1 Audio - Video Generation\n")
    print("Example prompts:")
    for i, p in enumerate(PROMPTS, 1):
        print(f"{i}. {p[:60]}...")
    
    choice = input("\nSelect example (1-5) or 'c' for custom: ")
    
    if choice.lower() == 'c':
        prompt = input("Enter your prompt: ")
    elif choice.isdigit() and 1 <= int(choice) <= 5:
        prompt = PROMPTS[int(choice) - 1]
    else:
        print("Invalid choice")
        exit(1)
    
    print(f"\nGenerating video with prompt: {prompt[:80]}...")
    generate_video(prompt)
