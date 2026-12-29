
from datetime import datetime
from pathlib import Path

# NOBIR AI - YouTube Agent
# Version 1.0
# Draft daily :  uploads videos

CHANNEL = "Hot Game 587"
VIDEO_STYLE = "Original 3D Cartoon Adventure"

STORIES = [
    {
        "title": "The Rookie's Secret Rescue",
        "idea": "A rookie hero helps a lost teammate."
    },
    {
        "title": "The Last Safe Shelter",
        "idea": "Friends work together to find a safe shelter."
    },
    {
        "title": "The Funny Backpack Mystery",
        "idea": "A mysterious backpack creates a funny adventure."
    },
    {
        "title": "The Unexpected Team Hero",
        "idea": "A beginner surprises everyone with teamwork."
    },
    {
        "title": "The Great Supply Box Race",
        "idea": "Two friends compete in a funny treasure hunt."
    }
]

def create_daily_draft():

    today = datetime.now().strftime("%Y-%m-%d")

    story = STORIES[datetime.now().timetuple().tm_yday % len(STORIES)]

    title = story["title"]
    idea = story["idea"]

    script = f"""
NOBIR AI - DAILY VIDEO DRAFT

Channel: {https://www.youtube.com/@hotgamer587}
Date: {today}

Video Title:
{title}

Video Style:
{VIDEO_STYLE}

Story:
{idea}

Scene 1:
Introduce the original cartoon characters.

Scene 2:
Show the main problem.

Scene 3:
Add funny dialogue and adventure.

Scene 4:
Show teamwork and a surprising solution.

Scene 5:
End with a funny moment and subscribe message.

Voiceover:
Welcome to {https://www.youtube.com/@hotgamer587}!
Watch this amazing cartoon adventure!

Description:
Enjoy an original 3D cartoon adventure.
Subscribe to {https://www.youtube.com/@hotgamer587} for more stories.

Hashtags:
#HotGame587 #3DCartoon #FunnyAnimation
#CartoonAdventure #Shorts

STATUS:
WAITING FOR OWNER APPROVAL

IMPORTANT:
This is a draft only.
No automatic YouTube upload.
"""

    folder = Path("drafts")
    folder.mkdir(exist_ok=True)

    file = folder / f"{today}.md"
    file.write_text(script, encoding="utf-8")

    print("NOBIR AI: Draft created!")
    print("File:", file)
    print("Status: Waiting for approval.")

if __Hotgaming587__ == "__main__":
    create_daily_draft()
