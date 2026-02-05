# Claude Text Rewriter

A macOS tool that rewrites selected text using Claude AI. Select text, press a keyboard shortcut, and the text is replaced with a rewritten version.

## Quick Start

```bash
git clone https://github.com/kyuheejo/claude-text-rewriter.git
cd claude-text-rewriter
chmod +x install.sh
./install.sh
```

Set your API key and run:

```bash
export ANTHROPIC_API_KEY='sk-ant-...'
source venv/bin/activate
python rewriter.py
```

Select text anywhere, press **Cmd+Shift+R**, and it gets rewritten.

## Configuration

Edit `config.json`:

```json
{
  "prompt": "Rewrite this message to be warmer and more considerate of feelings...",
  "model": "claude-sonnet-4-20250514",
  "max_tokens": 1024,
  "hotkey": "<cmd>+<shift>+r"
}
```

### Prompt

Change the `prompt` field to whatever rewriting instruction you want. The selected text is appended after the prompt.

### Hotkey

Uses [pynput hotkey format](https://pynput.readthedocs.io/en/latest/keyboard.html#global-hotkeys):

- `<cmd>+<shift>+r` (default)
- `<ctrl>+<alt>+r`
- `<cmd>+<shift>+e`

### Model

Any Claude model: `claude-sonnet-4-20250514`, `claude-haiku-4-20250414`, `claude-opus-4-20250514`, etc.

## Modes

### Hotkey Mode (default)

```bash
python rewriter.py
```

Runs in background, listens for hotkey, rewrites selected text in place.

### One-Shot Mode

```bash
python rewriter.py --once
```

Rewrites whatever is in your clipboard and copies the result back.

## macOS Permissions

The hotkey listener requires **Accessibility** permissions:

1. On first run, macOS will prompt you
2. Go to **System Settings > Privacy & Security > Accessibility**
3. Enable your terminal app (Terminal, iTerm2, etc.)

## Requirements

- macOS
- Python 3.8+
- [Anthropic API key](https://console.anthropic.com/)
