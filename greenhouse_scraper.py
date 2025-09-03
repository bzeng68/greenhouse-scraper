from datetime import date
import os
from serpapi import GoogleSearch

def scrape_greenhouse_jobs():
    today = date.today().isoformat()
    filename = f"jobs_queried/jobs_{today}.txt"

    query = f'site:greenhouse.io "software engineer" ("apply" OR "job description") after:{today} -"senior" -"staff" -"principal" -"lead" -"sr." -"iOS" -"mobile" -"android"'

    print(f"Running search: {query}\n")

    api_key = os.getenv("SERPAPI_API_KEY")
    if not api_key:
        raise ValueError("Missing SerpApi API key. Set SERPAPI_API_KEY in your environment.")

    params = {
        "q": query,
        "hl": "en",
        "api_key": api_key,
        "num": 50
    }

    search = GoogleSearch(params)
    results = search.get_dict()
    
    if "organic_results" in results:
        with open(filename, "w", encoding="utf-8") as f:
            for idx, result in enumerate(results["organic_results"], start=1):
                link = result.get("link")
                f.write(f"{idx}. {link}\n")
        print(f"Saved {len(results['organic_results'])} results to {filename}")
    else:
        print("No results found.")

if __name__ == "__main__":
    scrape_greenhouse_jobs()
