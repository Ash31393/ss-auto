import time
from datetime import datetime
from pathlib import Path

import mss

folder = Path("screenshots")
folder.mkdir(exist_ok=True)

interval = 5

with mss.mss() as sct:
    while True:
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        filename = folder / f"{timestamp}.png"

        sct.shot(mon=1, output=str(filename))

        print(f"Saved: {filename}")

        time.sleep(interval)
