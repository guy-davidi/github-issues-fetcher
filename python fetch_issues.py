### `fetch_issues.py`
```python
import requests

# Replace with your own username/repo
owner = "octocat"
repo = "Hello-World"

url = f"https://api.github.com/repos/{owner}/{repo}/issues"
response = requests.get(url)

if response.status_code == 200:
    issues = response.json()
    if issues:
        print("Open Issues:")
        for issue in issues:
            print(f"- {issue['title']}")
    else:
        print("No open issues found.")
else:
    print("Error:", response.status_code, response.text)
