import os
from dulwich import porcelain

def main():
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    git_dir = os.path.join(repo_dir, ".git")
    
    if not os.path.exists(git_dir):
        print(f"Initializing Git repository in '{repo_dir}'...")
        porcelain.init(repo_dir)
    else:
        print(f"Git repository already initialized.")

    files_to_add = [
        "README.md",
        "app.py",
        "chatbot.py",
        "create_index.py",
        "data.txt",
        "eval.py",
        "eval_results.txt",
        "bmscelogo.png",
        "requirements.txt",
        ".gitignore",
        ".env.example",
        "LICENSE"
    ]
    
    print("Staging files with Dulwich...")
    porcelain.add(repo_dir, paths=files_to_add)
    
    print("Creating git commit...")
    commit_msg = b"feat: Production-grade RAG upgrade, Glassmorphic UI, FAISS vector search & recruiter docs"
    try:
        commit_id = porcelain.commit(
            repo_dir, 
            message=commit_msg,
            author=b"Raghav Kaushal <raghavkaushal@example.com>",
            committer=b"Raghav Kaushal <raghavkaushal@example.com>"
        )
        print(f"Committed successfully! Commit SHA: {commit_id.decode('utf-8')[:8]}")
    except Exception as e:
        print(f"Commit note: {e}")

if __name__ == "__main__":
    main()
