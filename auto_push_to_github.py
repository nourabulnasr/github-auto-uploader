import os
import requests
import subprocess

# === CHANGE THESE ==
GITHUB_USERNAME = "nourabulnasr"  # Replace with your GitHub username
GITHUB_TOKEN = "GITHUB_TOKEN"  # Replace with your personal access token

PROJECT_PATHS = [
    r"C:\Users\noura\OneDrive\Desktop\ParkingLot Classification",
    r"C:\Users\noura\OneDrive\Desktop\Quiz Platform",
    r"C:\Users\noura\OneDrive\Desktop\CarDealer",
    r"C:\Users\noura\OneDrive\Desktop\Credit Card Approval",
    r"C:\Users\noura\OneDrive\Desktop\real-estate-prediction",
    r"C:\Users\noura\OneDrive\Desktop\SnakeGame",
    r"C:\Users\noura\OneDrive\Desktop\Feature extraction",
    r"C:\Users\noura\OneDrive\Desktop\GunsDetection",
    r"C:\Users\noura\OneDrive\Desktop\fake-news-detection",
    r"C:\Users\noura\OneDrive\Desktop\employee-turnover-predictions",
    r"C:\Users\noura\OneDrive\Desktop\loan-approval-prediction",
    r"C:\Users\noura\OneDrive\Desktop\vehicle-classification"
]


# ====================

def create_github_repo(repo_name):
    url = "https://api.github.com/user/repos"
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}"
    }
    data = {
        "name": repo_name,
        "private": False,
        "auto_init": False
    }
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 201:
        print(f"[+] GitHub repo created: {repo_name}")
    elif response.status_code == 422:
        print(f"[!] Repo '{repo_name}' already exists on GitHub.")
    else:
        print(f"[!] Failed to create repo {repo_name}: {response.json()}")

def upload_project(path):
    repo_name = os.path.basename(path)
    os.chdir(path)

    print(f"\n📦 Uploading: {repo_name}")

    # Git init & commit
    subprocess.run(["git", "init"])
    subprocess.run(["git", "add", "."])
    subprocess.run(["git", "commit", "-m", "Initial commit"])

    # Create repo on GitHub
    create_github_repo(repo_name)

    # Set remote and push
    remote_url = f"https://{GITHUB_USERNAME}:{GITHUB_TOKEN}@github.com/{GITHUB_USERNAME}/{repo_name}.git"
    subprocess.run(["git", "remote", "add", "origin", remote_url])
    subprocess.run(["git", "push", "-u", "origin", "master"])

for project_path in PROJECT_PATHS:
    if os.path.isdir(project_path):
        upload_project(project_path)
    else:
        print(f"[!] Path not found: {project_path}")
