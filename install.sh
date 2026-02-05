#!/bin/bash
set -e

echo "Setting up Claude Text Rewriter..."
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 is required. Install from https://python.org"
    exit 1
fi

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

echo ""
echo "=== Setup complete ==="
echo ""
echo "1. Set your Anthropic API key:"
echo "   export ANTHROPIC_API_KEY='sk-ant-...'"
echo ""
echo "2. Start the rewriter:"
echo "   source venv/bin/activate"
echo "   python rewriter.py"
echo ""
echo "3. Select text anywhere, press Cmd+Shift+R to rewrite."
echo ""
echo "4. Edit config.json to change the prompt, model, or hotkey."
echo ""
echo "NOTE: macOS will ask for Accessibility permissions on first run."
echo "Go to System Settings > Privacy & Security > Accessibility"
echo "and enable your terminal app."
