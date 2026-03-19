#!/usr/bin/env python3
"""
LinkedIn Job Search Scraper
Extract job listings from LinkedIn Jobs
"""

import argparse
import json
import asyncio
import urllib.parse
from playwright.async_api import async_playwright
from typing import Dict, List

async def scrape_linkedin_jobs(
    keywords: str,
    location: str,
    cookies: str,
    max_jobs: int = 25,
    remote_only: bool = True
) -> List[Dict]:
    """
    Scrape LinkedIn job listings
    
    Args:
        keywords: Job search keywords
        location: Job location
        cookies: LinkedIn cookies
        max_jobs: Maximum jobs to scrape
        remote_only: Filter for remote jobs only
    
    Returns:
        List of job dictionaries
    """
    jobs = []
    
    # Build search URL
    params = {
        'keywords': keywords,
        'location': location,
        'f_WT': '2' if remote_only else '',  # Remote filter
        'sortBy': 'DD'  # Most recent
    }
    
    search_url = f"https://www.linkedin.com/jobs/search/?{urllib.parse.urlencode(params)}"
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            viewport={'width': 1920, 'height': 1080}
        )
        
        # Set cookies
        cookie_list = []
        for cookie in cookies.split(';'):
            if '=' in cookie:
                name, value = cookie.strip().split('=', 1)
                cookie_list.append({
                    'name': name,
                    'value': value,
                    'domain': '.linkedin.com',
                    'path': '/'
                })
        
        await context.add_cookies(cookie_list)
        page = await context.new_page()
        
        try:
            await page.goto(search_url, wait_until='networkidle', timeout=60000)
            
            # Wait for job listings
            await page.wait_for_selector('.jobs-search__results-list', timeout=10000)
            
            # Scroll to load more jobs
            for _ in range(3):
                await page.evaluate('window.scrollTo(0, document.body.scrollHeight)')
                await asyncio.sleep(2)
            
            # Extract job cards
            job_cards = await page.query_selector_all('.jobs-search-results__list-item')
            
            for card in job_cards[:max_jobs]:
                try:
                    # Click to load details
                    await card.click()
                    await asyncio.sleep(1)
                    
                    # Extract job details
                    title_elem = await card.query_selector('.job-card-list__title')
                    company_elem = await card.query_selector('.job-card-container__company-name')
                    location_elem = await card.query_selector('.job-card-container__metadata-item')
                    
                    title = await title_elem.text_content() if title_elem else ''
                    company = await company_elem.text_content() if company_elem else ''
                    location = await location_elem.text_content() if location_elem else ''
                    
                    # Get job ID from URL
                    link_elem = await card.query_selector('a')
                    href = await link_elem.get_attribute('href') if link_elem else ''
                    job_id = href.split('?')[0].split('-')[-1] if href else ''
                    
                    job = {
                        'title': title.strip() if title else '',
                        'company': company.strip() if company else '',
                        'location': location.strip() if location else '',
                        'job_id': job_id,
                        'url': f"https://www.linkedin.com/jobs/view/{job_id}/"
                    }
                    
                    jobs.append(job)
                    
                except Exception as e:
                    continue
            
        except Exception as e:
            print(f"Error scraping jobs: {e}")
        
        finally:
            await browser.close()
    
    return jobs

def main():
    parser = argparse.ArgumentParser(description='LinkedIn Job Search')
    parser.add_argument('--keywords', required=True, help='Job keywords')
    parser.add_argument('--location', default='Remote', help='Job location')
    parser.add_argument('--cookies', required=True, help='LinkedIn cookies')
    parser.add_argument('--max-jobs', type=int, default=25, help='Max jobs to scrape')
    parser.add_argument('--remote-only', action='store_true', help='Remote jobs only')
    parser.add_argument('--output', help='Output JSON file')
    
    args = parser.parse_args()
    
    jobs = asyncio.run(scrape_linkedin_jobs(
        keywords=args.keywords,
        location=args.location,
        cookies=args.cookies,
        max_jobs=args.max_jobs,
        remote_only=args.remote_only
    ))
    
    result = {
        'search': {
            'keywords': args.keywords,
            'location': args.location,
            'remote_only': args.remote_only
        },
        'jobs_found': len(jobs),
        'jobs': jobs
    }
    
    json_output = json.dumps(result, indent=2, ensure_ascii=False)
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(json_output)
        print(f"Jobs saved to {args.output}")
    else:
        print(json_output)

if __name__ == '__main__':
    main()
