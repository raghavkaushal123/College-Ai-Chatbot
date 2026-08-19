import os
import sys
import ssl
from dulwich import porcelain

# Disable SSL verification for Python HTTPS context if certifi missing
ssl._create_default_https_context = ssl._create_unverified_context

def push_repo(github_token=None):
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    
    if github_token:
        remote_url = f"https://{github_token}@github.com/raghavkaushal123/College-Ai-Chatbot.git"
    else:
        remote_url = "https://github.com/raghavkaushal123/College-Ai-Chatbot.git"
        
    print(f"Target GitHub Remote: https://github.com/raghavkaushal123/College-Ai-Chatbot.git")
    
    try:
        print("Pushing repository commit to GitHub...")
        porcelain.push(repo_dir, remote_location=remote_url, refspecs=b"refs/heads/main")
        print("🎉 Successfully pushed project to GitHub!")
    except Exception as e:
        print(f"Push response: {e}")
        print("\n--- Manual Push Instructions ---")
        print("To push from your terminal, run:")
        print("  git remote add origin https://github.com/raghavkaushal123/College-Ai-Chatbot.git")
        print("  git branch -M main")
        print("  git push -u origin main")

if __name__ == "__main__":
    token = sys.argv[1] if len(sys.argv) > 1 else os.getenv("GITHUB_TOKEN")
    push_repo(token)
