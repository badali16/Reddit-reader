#!/usr/bin/env python3
"""
Simple Reddit API Reader
A general utility script to fetch and search Reddit posts using PRAW (Python Reddit API Wrapper).
"""

import os
import sys
import argparse
from typing import List, Dict, Any
import praw
from praw.exceptions import PRAWException

# Configuration from environment variables
REDDIT_CLIENT_ID = os.environ.get("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = os.environ.get("REDDIT_CLIENT_SECRET")
REDDIT_USER_AGENT = os.environ.get("REDDIT_USER_AGENT", "python:reddit-reader:v1.0")

def get_reddit_client() -> praw.Reddit:
    """Initialize and return the PRAW Reddit client."""
    if not REDDIT_CLIENT_ID or not REDDIT_CLIENT_SECRET:
        print(
            "Error: Missing Reddit API credentials.\n"
            "Please set the 'REDDIT_CLIENT_ID' and 'REDDIT_CLIENT_SECRET' environment variables.",
            file=sys.stderr
        )
        sys.exit(1)
        
    return praw.Reddit(
        client_id=REDDIT_CLIENT_ID,
        client_secret=REDDIT_CLIENT_SECRET,
        user_agent=REDDIT_USER_AGENT
    )

def search_reddit_news(
    reddit: praw.Reddit,
    query: str,
    subreddit_name: str = "all",
    limit: int = 10,
    time_filter: str = "week"
) -> List[Dict[str, Any]]:
    """
    Search a subreddit (or all) for a query and return matching submissions.
    """
    try:
        subreddit = reddit.subreddit(subreddit_name)
        # sort options: relevance, hot, top, new, comments
        results = subreddit.search(query, sort="relevance", time_filter=time_filter, limit=limit)
        
        posts = []
        for submission in results:
            posts.append({
                "title": submission.title,
                "score": submission.score,
                "url": submission.url,
                "permalink": f"https://www.reddit.com{submission.permalink}",
                "subreddit": submission.subreddit.display_name,
                "created_utc": submission.created_utc,
                "num_comments": submission.num_comments,
                "selftext_preview": submission.selftext[:300] if submission.selftext else ""
            })
        return posts
    except PRAWException as e:
        print(f"Reddit API Error during search: {e}", file=sys.stderr)
        return []

def get_subreddit_hot(
    reddit: praw.Reddit,
    subreddit_name: str,
    limit: int = 10
) -> List[Dict[str, Any]]:
    """
    Fetch the hot submissions from a specific subreddit.
    """
    try:
        subreddit = reddit.subreddit(subreddit_name)
        results = subreddit.hot(limit=limit)
        
        posts = []
        for submission in results:
            if submission.stickied:
                continue  # skip pinned posts
            posts.append({
                "title": submission.title,
                "score": submission.score,
                "url": submission.url,
                "permalink": f"https://www.reddit.com{submission.permalink}",
                "subreddit": submission.subreddit.display_name,
                "created_utc": submission.created_utc,
                "num_comments": submission.num_comments,
                "selftext_preview": submission.selftext[:300] if submission.selftext else ""
            })
        return posts
    except PRAWException as e:
        print(f"Reddit API Error during hot fetch: {e}", file=sys.stderr)
        return []

def main():
    parser = argparse.ArgumentParser(description="Reddit News Reader CLI using PRAW")
    parser.add_argument(
        "--query",
        type=str,
        default="Local LLM",
        help="Search query topic (e.g. 'Local LLMs', 'AI')"
    )
    parser.add_argument(
        "--subreddit",
        type=str,
        default="all",
        help="Subreddit to search or query (e.g. 'LocalLlama', 'artificial')"
    )
    parser.add_argument(
        "--mode",
        choices=["search", "hot"],
        default="search",
        help="Query mode: 'search' across subreddit or 'hot' listing of subreddit"
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=5,
        help="Number of results to fetch"
    )
    parser.add_argument(
        "--time",
        choices=["hour", "day", "week", "month", "year", "all"],
        default="week",
        help="Time filter for search (default: week)"
    )

    args = parser.parse_args()

    # Get PRAW client
    reddit = get_reddit_client()

    print(f"Fetching Reddit data: Mode={args.mode}, Subreddit=r/{args.subreddit}, Limit={args.limit}...")
    
    if args.mode == "search":
        posts = search_reddit_news(
            reddit,
            query=args.query,
            subreddit_name=args.subreddit,
            limit=args.limit,
            time_filter=args.time
        )
    else:
        posts = get_subreddit_hot(
            reddit,
            subreddit_name=args.subreddit,
            limit=args.limit
        )

    if not posts:
        print("No posts found or an error occurred.")
        return

    print(f"\nFound {len(posts)} posts:")
    print("=" * 80)
    for idx, post in enumerate(posts, 1):
        print(f"{idx}. {post['title']}")
        print(f"   Subreddit: r/{post['subreddit']} | Score: {post['score']} | Comments: {post['num_comments']}")
        print(f"   Link: {post['url']}")
        print(f"   Reddit Thread: {post['permalink']}")
        if post['selftext_preview']:
            # Indent preview text
            preview = post['selftext_preview'].replace('\n', '\n      ')
            print(f"   Preview: {preview}...")
        print("-" * 80)

if __name__ == "__main__":
    main()
