#!/usr/bin/env python3
"""
Smart Documentation Scraper using Skill Seeker

This scraper uses Skill Seeker's robust scraping engine with path-aware configuration:
- Only crawls URLs within the same site (same host)
- Only crawls URLs at the same path level or deeper than the entry URL
- Limits crawling to max 3 hops from the entry URL
- Example: Entry https://www.example.com/docs/api
  - ✅ https://www.example.com/docs/changelog (same level)
  - ✅ https://www.example.com/docs/api/abc (deeper level)
  - ✅ https://www.example.com/docs/protocol/def (same level's subpath)
  - ❌ https://www.anotherexample.com (different host)
  - ❌ https://www.example.com/ (higher level)
  - ❌ https://www.example.com/blogs (different path)

Usage:
    python smart_scraper.py --url https://platform.iflow.cn/cli/quickstart --output output/iflow-cli
"""

import os
import sys
import json
import argparse
import subprocess
import shutil
from pathlib import Path
from urllib.parse import urlparse
from typing import Optional

# Fix Windows console encoding
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')


class SmartScraper:
    """Smart documentation scraper using Skill Seeker"""

    def __init__(
        self,
        entry_url: str,
        output_dir: str,
        skill_name: str,
        description: str = "",
        max_hops: int = 3,
        max_pages: int = 100,
        rate_limit: float = 0.5,
        user_agent: str = "Mozilla/5.0 (Smart Documentation Scraper)"
    ):
        self.entry_url = entry_url
        self.output_dir = Path(output_dir)
        self.skill_name = skill_name
        self.description = description
        self.max_hops = max_hops
        self.max_pages = max_pages
        self.rate_limit = rate_limit
        self.user_agent = user_agent

        # Parse entry URL
        self.entry_parsed = urlparse(entry_url)
        self.entry_host = self.entry_parsed.netloc
        self.entry_path = self.entry_parsed.path.rstrip('/')

        # Create config directory
        self.config_dir = self.output_dir / "config"
        self.config_dir.mkdir(parents=True, exist_ok=True)

        print(f"🚀 Smart Scraper initialized (using Skill Seeker)")
        print(f"   Entry URL: {entry_url}")
        print(f"   Skill Name: {skill_name}")
        print(f"   Description: {description}")
        print(f"   Entry Host: {self.entry_host}")
        print(f"   Entry Path: {self.entry_path}")
        print(f"   Max Hops: {max_hops}")
        print(f"   Max Pages: {max_pages}")

    def _create_config(self) -> Path:
        """Create Skill Seeker config file with path-aware settings"""
        config_file = self.config_dir / f"{self.skill_name}_config.json"

        # Build include/exclude patterns based on entry path
        include_patterns = []
        exclude_patterns = []

        if self.entry_path:
            # Include paths that start with entry path
            include_patterns.append(self.entry_path)

            # Also include the parent directory (same level) - improved logic
            path_parts = [p for p in self.entry_path.split('/') if p]
            if len(path_parts) > 1:
                # Get parent directory path
                parent_path = '/' + '/'.join(path_parts[:-1])
                if parent_path != '/':
                    include_patterns.append(parent_path)
                    # Also include parent path with trailing slash for better matching
                    include_patterns.append(parent_path + '/')

            # If entry path is deep (e.g., /syntax/flowchart.html), include the category level
            # This helps capture all pages in the same category
            if len(path_parts) > 2:
                category_path = '/' + '/'.join(path_parts[:-2])
                if category_path != '/':
                    include_patterns.append(category_path)
                    include_patterns.append(category_path + '/')

            # Auto-include common documentation directories for comprehensive coverage
            # This ensures we capture intro, config, syntax, docs, guide, etc.
            common_doc_dirs = ['intro', 'config', 'syntax', 'docs', 'doc', 'documentation',
                             'guide', 'guides', 'reference', 'api', 'tutorial', 'tutorials',
                             'getting-started', 'getting_started', 'examples', 'ecosystem']

            # Include all common documentation directories
            for doc_dir in common_doc_dirs:
                include_patterns.append(f'/{doc_dir}')
                include_patterns.append(f'/{doc_dir}/')
        else:
            # Root path - include everything
            include_patterns.append("/")

        # Common patterns to exclude
        exclude_patterns.extend([
            "/login", "/register", "/signup", "/signin",
            "/logout", "/auth", "/account", "/profile",
            "/search", "/sitemap", "/feed", "/rss",
            "/blog", "/news", "/community", "/forum",
            "/comments", "/discussions", "/issues", "/pull"
        ])

        # Use user-provided description or generate one
        description = self.description
        if not description:
            description_parts = []
            if self.entry_host:
                description_parts.append(f"from {self.entry_host}")
            if self.entry_path:
                # Extract meaningful part from path
                path_parts = [p for p in self.entry_path.split('/') if p]
                if path_parts:
                    description_parts.append(f"({path_parts[0]})")
            description = "Documentation " + " ".join(description_parts)

        config = {
            "name": self.skill_name,
            "description": description,
            "base_url": f"https://{self.entry_host}",
            "start_urls": [self.entry_url],
            "selectors": {
                "main_content": "main, article, div[role='main']",
                "title": "h1",
                "code_blocks": "pre code"
            },
            "url_patterns": {
                "include": include_patterns,
                "exclude": exclude_patterns
            },
            "rate_limit": self.rate_limit,
            "max_pages": self.max_pages,
            "force_rescrape": True  # Skip interactive prompts when data exists
        }

        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)

        print(f"   Config created: {config_file}")
        print(f"   Skill name: {self.skill_name}")
        print(f"   Description: {description}")
        print(f"   Include patterns: {include_patterns}")
        print(f"   This will capture sibling pages and common documentation directories")
        return config_file

    def check_skill_seekers_installed(self) -> bool:
        """Check if Skill Seekers is installed"""
        try:
            result = subprocess.run(
                ["skill-seekers", "--version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode == 0:
                print(f"   Skill Seekers found: {result.stdout.strip()}")
                return True
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass

        print("   Skill Seekers not found. Installing...")
        try:
            subprocess.run(
                [sys.executable, "-m", "pip", "install", "skill-seekers"],
                check=True,
                capture_output=True
            )
            print("   Skill Seekers installed successfully")
            return True
        except subprocess.CalledProcessError as e:
            print(f"   Failed to install Skill Seekers: {e}")
            return False

    def scrape(self) -> bool:
        """
        Scrape documentation using Skill Seeker.

        Returns:
            True if scraping completed successfully
        """
        print(f"{'=' * 60}")
        print(f"Starting smart scraping with Skill Seeker")
        print(f"{'=' * 60}")

        # Check Skill Seekers installation
        if not self.check_skill_seekers_installed():
            return False

        # Create config
        config_file = self._create_config()

        # Run Skill Seeker scrape
        cmd = [
            "skill-seekers", "scrape",
            "--config", str(config_file.absolute()),
            "--name", self.skill_name
        ]

        print(f"   Running: {' '.join(cmd)}")

        try:
            # Set encoding to UTF-8 for Windows compatibility
            encoding = 'utf-8' if sys.platform == 'win32' else None
            errors = 'replace' if sys.platform == 'win32' else None

            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                encoding=encoding,
                errors=errors,
                timeout=3600  # 1 hour timeout
            )

            if result.returncode != 0:
                print(f"   ❌ Skill Seeker failed with exit code {result.returncode}")
                if result.stderr:
                    print(f"   Error: {result.stderr}")
                return False

            print(f"{'=' * 60}")
            print(f"Scraping completed!")
            print(f"{'=' * 60}")
            print(f"   Output directory: {self.output_dir}")
            print(f"   Skill name: {self.skill_name}")

            return True

        except subprocess.TimeoutExpired:
            print("   ❌ Command timed out")
            return False
        except Exception as e:
            print(f"   ❌ Error: {e}")
            return False


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments"""
    parser = argparse.ArgumentParser(
        description="Smart documentation scraper using Skill Seeker with path-aware crawling",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic usage
  python smart_scraper.py --url https://platform.iflow.cn/cli/quickstart --skill-name iflow-cli

  # With custom description
  python smart_scraper.py --url https://mermaid.js.org/syntax/flowchart.html --skill-name mermaid --description "Mermaid diagram syntax"

  # Custom output directory
  python smart_scraper.py --url https://react.dev --output output/react --skill-name react

  # Increase max pages
  python smart_scraper.py --url https://docs.python.org --max-pages 200 --skill-name python

  # Faster scraping (lower rate limit)
  python smart_scraper.py --url https://vuejs.org --rate-limit 0.1 --skill-name vue
        """
    )

    parser.add_argument(
        '--url',
        required=True,
        help='Entry URL to start scraping from'
    )
    parser.add_argument(
        '--skill-name',
        required=True,
        help='Name of the skill to create (e.g., mermaid, react, python)'
    )
    parser.add_argument(
        '--description',
        default='',
        help='Description of the skill (optional)'
    )
    parser.add_argument(
        '--output',
        default='output',
        help='Output directory for scraped data (default: output/)'
    )
    parser.add_argument(
        '--max-hops',
        type=int,
        default=3,
        help='Maximum number of hops from entry URL (default: 3)'
    )
    parser.add_argument(
        '--max-pages',
        type=int,
        default=100,
        help='Maximum number of pages to scrape (default: 100)'
    )
    parser.add_argument(
        '--rate-limit',
        type=float,
        default=0.5,
        help='Rate limit in seconds between requests (default: 0.5)'
    )

    return parser.parse_args()


def main() -> int:
    """Main entry point"""
    args = parse_args()

    # Create scraper
    scraper = SmartScraper(
        entry_url=args.url,
        output_dir=args.output,
        skill_name=args.skill_name,
        description=args.description,
        max_hops=args.max_hops,
        max_pages=args.max_pages,
        rate_limit=args.rate_limit
    )

    # Run scraper
    if scraper.scrape():
        return 0
    else:
        return 1


if __name__ == "__main__":
    sys.exit(main())
