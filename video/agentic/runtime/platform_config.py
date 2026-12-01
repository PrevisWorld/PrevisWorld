"""Host paths only; no evaluation policy."""
import os, shutil
from pathlib import Path
FFMPEG=os.environ.get('V2V_FFMPEG') or shutil.which('ffmpeg') or 'ffmpeg'
FFPROBE=os.environ.get('V2V_FFPROBE') or shutil.which('ffprobe') or 'ffprobe'
fonts=[os.environ.get('V2V_FONT',''),'/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
       '/usr/share/fonts/dejavu/DejaVuSans.ttf','/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf',
       '/usr/share/fonts/google-droid/DroidSansFallback.ttf','/usr/share/fonts/google-droid/DroidSans.ttf',
       '/System/Library/Fonts/Supplemental/Arial.ttf']
FONT=next((p for p in fonts if p and Path(p).is_file()),'DejaVuSans.ttf')
