from db import get_connection
import requests
import re

GITHUB_USERNAME = "atharvpatil1510"
GITHUB_REPOSITORY = "BugFlow"

GITHUB_API_URL = (
    f"https://api.github.com/repos/"
    f"{GITHUB_USERNAME}/{GITHUB_REPOSITORY}"
)


def test_github_connection():
    try:
        response = requests.get(
            GITHUB_API_URL,
            headers={"Accept": "application/vnd.github+json"},
            timeout=10
        )

        if response.status_code == 200:
            print("GitHub connection successful!")
            return True

        print("GitHub connection failed:", response.status_code)
        return False

    except requests.RequestException as error:
        print("Connection error:", error)
        return False


def extract_bugflow_issue(message):
    pattern = r"(?:BugFlow[- ]?|BugFlow Issue #)(\d+)"

    match = re.search(pattern, message, re.IGNORECASE)

    if match:
        return int(match.group(1))

    return None


def get_github_commits():
    try:
        response = requests.get(
            f"{GITHUB_API_URL}/commits",
            headers={"Accept": "application/vnd.github+json"},
            params={"per_page": 10},
            timeout=10
        )

        response.raise_for_status()

        commits = response.json()

        print("\nLatest GitHub Commits\n")

        for commit in commits:
            commit_id = commit["sha"][:7]
            message = commit["commit"]["message"]
            author = commit["commit"]["author"]["name"]

            print("Commit ID:", commit_id)
            print("Message:", message)
            print("Author:", author)

            issue_id = extract_bugflow_issue(message)

            if issue_id:
                print("Linked BugFlow Issue:", issue_id)
            else:
                print("Linked BugFlow Issue: No reference found")

            print("-" * 40)
            print("Fetched commits:", len(commits))
        return commits

    except requests.RequestException as error:
        print("Unable to fetch commits:", error)
        return []


if __name__ == "__main__":
    if test_github_connection():
        get_github_commits()


def save_github_commits(commits):
    print("Database save function executed.")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        for commit in commits:

            sha = commit["sha"]
            message = commit["commit"]["message"]
            author = commit["commit"]["author"]["name"]
            commit_url = commit["html_url"]

            bug_id = extract_bugflow_issue(message)

            cursor.execute("""
                INSERT INTO github_commits
                (commit_sha, commit_message, author_name, bug_id, commit_url)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (commit_sha)
                DO UPDATE SET
                    commit_message = EXCLUDED.commit_message,
                    author_name = EXCLUDED.author_name,
                    bug_id = EXCLUDED.bug_id,
                    commit_url = EXCLUDED.commit_url
            """, (sha, message, author, bug_id, commit_url))

        connection.commit()

        print("GitHub commits saved successfully!")

    finally:
        cursor.close()
        connection.close()

if __name__ == "__main__":

    commits = get_github_commits()

    if commits:
        save_github_commits(commits)
        print(f"Total commits processed: {len(commits)}")
    else:
        print("No GitHub commits found.")