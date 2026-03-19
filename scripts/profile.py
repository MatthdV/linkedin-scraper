#!/usr/bin/env python3
"""
LinkedIn Profile Scraper
Extract profile data with authentication
"""

import argparse
import json
import asyncio
import re
from playwright.async_api import async_playwright
from typing import Dict, List, Optional

async def scrape_linkedin_profile(
    profile_url: str,
    cookies: str,
    timeout: int = 60000
) -> Dict:
    """
    Scrape LinkedIn profile
    
    Args:
        profile_url: LinkedIn profile URL
        cookies: Cookie string (li_at=...;JSESSIONID=...)
        timeout: Page load timeout
    
    Returns:
        Dict with profile data
    """
    result = {
        'url': profile_url,
        'name': '',
        'headline': '',
        'about': '',
        'experiences': [],
        'education': [],
        'skills': [],
        'success': False,
        'error': None
    }
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        )
        
        # Parse and set cookies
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
            # Navigate to profile
            await page.goto(profile_url, wait_until='networkidle', timeout=timeout)
            
            # Wait for profile content
            await page.wait_for_selector('h1', timeout=10000)
            
            # Extract name
            name_elem = await page.query_selector('h1')
            if name_elem:
                result['name'] = await name_elem.text_content() or ''
                result['name'] = result['name'].strip()
            
            # Extract headline
            headline_selectors = [
                '.text-body-medium',
                '[data-test-id="profile-headline"]',
                '.pv-text-details__left-panel .text-body-medium'
            ]
            for selector in headline_selectors:
                elem = await page.query_selector(selector)
                if elem:
                    result['headline'] = await elem.text_content() or ''
                    result['headline'] = result['headline'].strip()
                    break
            
            # Extract about section
            about_selectors = [
                '.pv-about__summary-text',
                '.pv-shared-text-with-see-more',
                '[data-test-id="about-section"]'
            ]
            for selector in about_selectors:
                elem = await page.query_selector(selector)
                if elem:
                    result['about'] = await elem.text_content() or ''
                    result['about'] = result['about'].strip()
                    break
            
            # Extract experiences
            exp_section = await page.query_selector('#experience')
            if exp_section:
                exp_items = await exp_section.query_selector_all('li')
                for item in exp_items[:5]:  # Limit to 5 experiences
                    title_elem = await item.query_selector('.t-bold')
                    company_elem = await item.query_selector('.t-14')
                    date_elem = await item.query_selector('.t-14.t-normal')
                    
                    if title_elem:
                        exp = {
                            'title': await title_elem.text_content() or '',
                            'company': await company_elem.text_content() if company_elem else '',
                            'date': await date_elem.text_content() if date_elem else ''
                        }
                        result['experiences'].append(exp)
            
            # Extract skills
            skills_section = await page.query_selector('#skills')
            if skills_section:
                skill_items = await skills_section.query_selector_all('.pv-skill-category-entity__name-text')
                for item in skill_items[:10]:  # Limit to 10 skills
                    skill = await item.text_content()
                    if skill:
                        result['skills'].append(skill.strip())
            
            result['success'] = True
            
        except Exception as e:
            result['error'] = str(e)
            print(f"Error: {e}")
        
        finally:
            await browser.close()
    
    return result

def main():
    parser = argparse.ArgumentParser(description='LinkedIn Profile Scraper')
    parser.add_argument('--url', required=True, help='LinkedIn profile URL')
    parser.add_argument('--cookies', required=True, help='Cookies (li_at=...;JSESSIONID=...)')
    parser.add_argument('--output', help='Output JSON file')
    
    args = parser.parse_args()
    
    result = asyncio.run(scrape_linkedin_profile(
        profile_url=args.url,
        cookies=args.cookies
    ))
    
    json_output = json.dumps(result, indent=2, ensure_ascii=False)
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(json_output)
        print(f"Profile saved to {args.output}")
    else:
        print(json_output)

if __name__ == '__main__':
    main()
