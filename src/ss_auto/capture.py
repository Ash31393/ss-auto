from datetime import datetime
from pathlib import Path

import mss


def capture_single_screenshot(
    output_dir: Path = Path("screenshots"),
    monitor_number: int = 1,
) -> Path:
    """Capture one screenshot from the selected monitor and return the saved file path."""
    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    output_path = output_dir / f"{timestamp}.png"

    with mss.mss() as sct:
        sct.shot(mon=monitor_number, output=str(output_path))

    return output_path
