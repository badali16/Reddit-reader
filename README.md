# Reddit Reader

A simple command-line Python application that interfaces with the Reddit API using [PRAW](https://praw.readthedocs.io/) (Python Reddit API Wrapper) to query and search for recent news on topics such as AI, Machine Learning, and Local LLMs.

## Prerequisites

- Python 3.8 or higher
- A Reddit account
- Reddit API credentials (client ID and client secret)

## Setting up Reddit API Credentials

To use this application, you must register an application on Reddit to obtain your API credentials:

1. Log into your Reddit account.
2. Go to the [Reddit App Preferences](https://www.reddit.com/prefs/apps).
3. Click the **"create another app..."** button at the bottom of the page.
4. Fill in the form:
   - **Name:** Any name you like (e.g., `reddit-reader-cli`).
   - **App Type:** Select **script** (this is crucial for command-line helpers).
   - **Description:** An optional description.
   - **About URL / Redirect URI:** You can use `http://localhost:8080` or `http://127.0.0.1`.
5. Click **"create app"**.
6. Note down your credentials:
   - The **Client ID** is the string displayed directly under your app name/description (e.g., `aBcDeFg12345`).
   - The **Client Secret** is labeled as **"secret"** (e.g., `xYz1234567890abcdef...`).

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/Reddit-reader.git
   cd Reddit-reader
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Set the following environment variables with your Reddit API credentials before running the application:

### On Windows (Command Prompt):
```cmd
set REDDIT_CLIENT_ID=your_client_id_here
set REDDIT_CLIENT_SECRET=your_client_secret_here
```

### On Windows (PowerShell):
```powershell
$env:REDDIT_CLIENT_ID="your_client_id_here"
$env:REDDIT_CLIENT_SECRET="your_client_secret_here"
```

### On macOS/Linux:
```bash
export REDDIT_CLIENT_ID="your_client_id_here"
export REDDIT_CLIENT_SECRET="your_client_secret_here"
```

## Usage

Run the script from the command line:

```bash
python reddit_reader.py [options]
```

### Options:

- `--query`: Search query topic (default: `"Local LLM"`).
- `--subreddit`: Subreddit to search/query (default: `"all"`, e.g., `LocalLlama`, `artificial`).
- `--mode`: Query mode (`search` to search or `hot` to get hot posts).
- `--limit`: Number of results to fetch (default: `5`).
- `--time`: Time filter for search results: `hour`, `day`, `week`, `month`, `year`, `all` (default: `week`).

### Examples:

1. Search all of Reddit for recent posts about "Local LLMs" from the past week:
   ```bash
   python reddit_reader.py --query "Local LLM"
   ```

2. Search specifically within the `r/LocalLlama` subreddit:
   ```bash
   python reddit_reader.py --subreddit LocalLlama --query "fine-tuning"
   ```

3. Fetch the hot posts from the `r/artificial` subreddit:
   ```bash
   python reddit_reader.py --subreddit artificial --mode hot --limit 10
   ```