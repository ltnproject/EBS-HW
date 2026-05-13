name: Update G.6 Homework

on:
  schedule:
    # Every Monday at 06:00 Bangkok time (23:00 UTC Sunday)
    - cron: "0 23 * * 0"
    # Also every weekday morning as backup
    - cron: "0 23 * * 1-4"
  workflow_dispatch:   # Allow manual trigger from GitHub UI

jobs:
  update:
    runs-on: ubuntu-latest
    permissions:
      contents: write   # Needed to commit back to repo

    steps:
      - name: Checkout repo
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install dependencies
        run: pip install requests beautifulsoup4

      - name: Fetch and update homework
        run: python fetch_homework.py

      - name: Commit updated index.html
        run: |
          git config user.name  "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add index.html
          # Only commit if something changed
          git diff --cached --quiet || git commit -m "chore: update G.6 homework $(date +'%Y-%m-%d')"
          git push
