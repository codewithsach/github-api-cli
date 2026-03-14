import os
import sys
import requests
from datetime import datetime
from tabulate import tabulate

BASE_URL = "https://api.github.com"
TOKEN = os.getenv("GITHUB_TOKEN")

if not TOKEN:
    print("Error: GITHUB_TOKEN is not set.")
    sys.exit(1)

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github+json"
}


def handle_error(response):
    if response.status_code == 401:
        print("Error: Authentication failed. Check your GitHub token.")
        sys.exit(1)
    elif response.status_code == 403:
        print("Error: Access forbidden or rate limit exceeded.")
        sys.exit(1)
    elif response.status_code == 404:
        print("Error: Resource not found.")
        sys.exit(1)
    elif response.status_code != 200:
        print(f"Error: Request failed with status code {response.status_code}")
        print(response.text)
        sys.exit(1)


def get_user():
    response = requests.get(f"{BASE_URL}/user", headers=HEADERS)
    handle_error(response)
    data = response.json()

    print("Username:", data["login"])
    print("Public repos:", data["public_repos"])
    print("Followers:", data["followers"])


def get_repos():
    response = requests.get(f"{BASE_URL}/user/repos", headers=HEADERS)
    handle_error(response)
    repos = response.json()

    if not repos:
        print("No repositories found.")
        return

    table = []

    for repo in repos:
        visibility = "Private" if repo["private"] else "Public"
        language = repo["language"] if repo["language"] else "Not specified"

        table.append([repo["name"], language, visibility])

    print(tabulate(table, headers=["Repository", "Language", "Visibility"]))


def get_followers():
    user_response = requests.get(f"{BASE_URL}/user", headers=HEADERS)
    handle_error(user_response)
    username = user_response.json()["login"]

    response = requests.get(f"{BASE_URL}/users/{username}/followers")
    handle_error(response)
    followers = response.json()

    if not followers:
        print("No followers found.")
        return

    for user in followers:
        print(user["login"])


def get_rate_limit():
    response = requests.get(f"{BASE_URL}/rate_limit", headers=HEADERS)
    handle_error(response)
    data = response.json()

    core = data["resources"]["core"]
    reset_time = datetime.fromtimestamp(core["reset"])

    print("GitHub API Rate Limit")
    print("Limit:", core["limit"])
    print("Remaining:", core["remaining"])
    print("Reset time:", reset_time)


def lookup_user(username):
    response = requests.get(f"{BASE_URL}/users/{username}")
    handle_error(response)
    data = response.json()

    print("Username:", data["login"])
    print("Public repos:", data["public_repos"])
    print("Followers:", data["followers"])
    print("Following:", data["following"])


def repo_info(username, repo_name):
    response = requests.get(f"{BASE_URL}/repos/{username}/{repo_name}")
    handle_error(response)
    repo = response.json()

    language = repo["language"] if repo["language"] else "Not specified"
    visibility = "Private" if repo["private"] else "Public"
    description = repo["description"] if repo["description"] else "No description"

    print("Repository Name:", repo["name"])
    print("Owner:", repo["owner"]["login"])
    print("Description:", description)
    print("Language:", language)
    print("Visibility:", visibility)
    print("Stars:", repo["stargazers_count"])
    print("Forks:", repo["forks_count"])


def print_usage():
    print("Usage:")
    print("  python cli.py user")
    print("  python cli.py repos")
    print("  python cli.py followers")
    print("  python cli.py rate-limit")
    print("  python cli.py lookup <username>")
    print("  python cli.py repo-info <username> <repo>")

def top_repos(username):
    response = requests.get(f"{BASE_URL}/users/{username}/repos")
    handle_error(response)

    repos = response.json()

    repos.sort(key=lambda x: x["stargazers_count"], reverse=True)

    table = []

    for repo in repos[:5]:
        table.append([repo["name"], repo["stargazers_count"]])

    print("\nTop repositories by stars:\n")
    print(tabulate(table, headers=["Repository", "Stars"]))

def analyze_user(username):
    user_response = requests.get(f"{BASE_URL}/users/{username}")
    handle_error(user_response)
    user_data = user_response.json()

    repo_response = requests.get(f"{BASE_URL}/users/{username}/repos")
    handle_error(repo_response)
    repos = repo_response.json()

    if repos:
        top_repo = max(repos, key=lambda x: x["stargazers_count"])
    else:
        top_repo = None

    print("\nGitHub User Analysis\n")

    print("Username:", user_data["login"])
    print("Public Repositories:", user_data["public_repos"])
    print("Followers:", user_data["followers"])
    print("Following:", user_data["following"])
    print("Account Created:", user_data["created_at"])

    if top_repo:
        print("\nTop Repository:", top_repo["name"])
        print("Stars:", top_repo["stargazers_count"])
        print("Language:", top_repo["language"])

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)

    command = sys.argv[1]

    if command == "user":
        get_user()
    elif command == "repos":
        get_repos()
    elif command == "followers":
        get_followers()
    elif command == "rate-limit":
        get_rate_limit()
    elif command == "lookup":
        if len(sys.argv) < 3:
            print("Usage: python cli.py lookup <username>")
            sys.exit(1)
        lookup_user(sys.argv[2])
    elif command == "repo-info":
        if len(sys.argv) < 4:
            print("Usage: python cli.py repo-info <username> <repo>")
            sys.exit(1)
        repo_info(sys.argv[2], sys.argv[3])
    elif command == "top-repos":
    	if len(sys.argv) < 3:
        	print("Usage: python cli.py top-repos <username>")
        	sys.exit(1)
    	top_repos(sys.argv[2])
    elif command == "analyze-user":
    	if len(sys.argv) < 3:
        	print("Usage: python cli.py analyze-user <username>")
        	sys.exit(1)

    	analyze_user(sys.argv[2])
    else:
        print("Unknown command")
        print_usage()
