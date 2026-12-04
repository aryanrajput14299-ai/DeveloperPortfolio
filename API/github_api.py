cat << 'EOF' > API/github_api.py
import json
import urllib.request

USERNAME = "aryanrajput14299-ai"
USER_URL = f"https://api.github.com/users/{USERNAME}"
REPOS_URL = f"https://api.github.com/users/{USERNAME}/repos?sort=updated"


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "DeveloperPortfolio-CLI"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    user = fetch_json(USER_URL)
    repos = fetch_json(REPOS_URL)

    print("=== GitHub Profile Summary ===")
    print(f"Name       : {user.get('name') or 'Aryan Rajput'}")
    print(f"Username   : {user.get('login')}")
    print(f"Public Repos: {user.get('public_repos')}")
    print(f"Followers  : {user.get('followers')}")
    print(f"Profile URL: {user.get('html_url')}\n")

    print("=== Repositories ===")
    for repo in repos:
        print(f"- {repo['name']} ({repo.get('language') or 'N/A'}) -> {repo['html_url']}")


if __name__ == "__main__":
    main()
EOF
