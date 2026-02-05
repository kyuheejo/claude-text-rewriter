#!/usr/bin/env python3
"""
Claude Text Rewriter for macOS

Select text, press a keyboard shortcut, and get it rewritten by Claude.

Usage:
  python rewriter.py          # Start hotkey listener (default: Cmd+Shift+R)
  python rewriter.py --once   # One-shot mode: rewrite current clipboard content
"""

import json
import os
import subprocess
import sys
import time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(SCRIPT_DIR, "config.json")


def load_config():
    with open(CONFIG_PATH) as f:
        return json.load(f)


def get_clipboard():
    return subprocess.run(["pbpaste"], capture_output=True, text=True).stdout


def set_clipboard(text):
    proc = subprocess.Popen(["pbcopy"], stdin=subprocess.PIPE)
    proc.communicate(text.encode("utf-8"))


def notify(title, message):
    escaped = message.replace("\\", "\\\\").replace('"', '\\"')
    subprocess.run(
        ["osascript", "-e", f'display notification "{escaped}" with title "{title}"'],
        capture_output=True,
    )


def simulate_keystroke(key, modifier="command down"):
    subprocess.run(
        [
            "osascript",
            "-e",
            f'tell application "System Events" to keystroke "{key}" using {modifier}',
        ],
        capture_output=True,
    )


def rewrite(text, config):
    import anthropic

    client = anthropic.Anthropic()
    response = client.messages.create(
        model=config.get("model", "claude-sonnet-4-20250514"),
        max_tokens=config.get("max_tokens", 1024),
        messages=[
            {
                "role": "user",
                "content": f"{config['prompt']}\n\nOriginal message:\n{text}",
            }
        ],
    )
    return response.content[0].text


def run_once():
    config = load_config()
    text = get_clipboard()
    if not text.strip():
        print("Error: clipboard is empty.", file=sys.stderr)
        sys.exit(1)
    print(f"Rewriting: {text[:80]}...")
    result = rewrite(text, config)
    set_clipboard(result)
    print("Result copied to clipboard:\n")
    print(result)


def run_hotkey():
    from pynput import keyboard

    config = load_config()
    hotkey_str = config.get("hotkey", "<cmd>+<shift>+r")

    print("Claude Text Rewriter running")
    print(f"  Hotkey: {hotkey_str}")
    print(f"  Prompt: {config['prompt'][:60]}...")
    print(f"  Model:  {config.get('model', 'claude-sonnet-4-20250514')}")
    print("\nPress Ctrl+C to stop.\n")

    def on_activate():
        try:
            # Brief delay so user can release the hotkey keys
            time.sleep(0.4)

            # Save current clipboard, then clear it
            old_clipboard = get_clipboard()
            set_clipboard("")
            time.sleep(0.1)

            # Copy selected text
            simulate_keystroke("c")
            time.sleep(0.5)
            text = get_clipboard()

            if not text.strip():
                set_clipboard(old_clipboard)
                notify("Claude Rewriter", "No text selected")
                return

            notify("Claude Rewriter", "Rewriting your text...")
            print(f"[{time.strftime('%H:%M:%S')}] Rewriting: {text[:60]}...")

            result = rewrite(text, config)
            set_clipboard(result)
            simulate_paste_delay = 0.1
            time.sleep(simulate_paste_delay)
            simulate_keystroke("v")

            notify("Claude Rewriter", "Text replaced!")
            print(f"[{time.strftime('%H:%M:%S')}] Done.\n")
        except Exception as e:
            set_clipboard(old_clipboard)
            notify("Claude Rewriter", f"Error: {str(e)[:50]}")
            print(f"Error: {e}", file=sys.stderr)

    with keyboard.GlobalHotKeys({hotkey_str: on_activate}) as h:
        h.join()


if __name__ == "__main__":
    if "--once" in sys.argv:
        run_once()
    else:
        run_hotkey()
