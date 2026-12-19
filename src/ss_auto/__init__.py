from ss_auto.capture import capture_single_screenshot


def main() -> None:
    saved_path = capture_single_screenshot()
    print(f"Saved: {saved_path}")
