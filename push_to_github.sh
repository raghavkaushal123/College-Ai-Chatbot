#!/bin/bash
# ======================================================
# BMSCE AI Assistant — GitHub Repository Deployment Script
# ======================================================

set -e

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$REPO_DIR"

echo "🚀 Preparing to push BMSCE AI Chatbot to GitHub..."
echo "Target: https://github.com/raghavkaushal123/College-Ai-Chatbot"

# Use virtualenv python git manager
if [ -f ".venv/bin/python" ]; then
    .venv/bin/python git_manager.py
    .venv/bin/python push_to_github.py "$1"
else
    python3 git_manager.py
    python3 push_to_github.py "$1"
fi

echo "✨ Done!"
