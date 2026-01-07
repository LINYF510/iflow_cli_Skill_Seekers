#!/usr/bin/env python3
"""
Skill Seekers Makeup - Generate Claude Skills from Content Sources

This script automates the creation of Claude skills from documentation websites,
GitHub repositories, and PDF files using the Skill_Seekers tool.

Usage:
    python generate_skill.py --name react --description "React framework" --urls https://react.dev
    python generate_skill.py --name typescript --repos microsoft/TypeScript
    python generate_skill.py --name manual --pdfs docs/manual.pdf
"""

import os
import sys
import json
import argparse
import subprocess
import shutil
from pathlib import Path
from typing import List, Optional, Dict, Any
from urllib.parse import urlparse

# Fix Windows console encoding
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')


class SkillGenerator:
    """Generates Claude skills using Skill_Seekers tool"""

    def __init__(
        self,
        name: str,
        description: str,
        urls: Optional[List[str]] = None,
        repos: Optional[List[str]] = None,
        pdfs: Optional[List[str]] = None,
        update: bool = False,
        async_mode: bool = True,
        workers: int = 4,
        output_dir: str = "output",
        skip_enhance: bool = False,
        skip_package: bool = False,
        skip_install: bool = False,
        global_mode: bool = False,
        verbose: bool = False,
        smart_scrape: bool = False
    ):
        self.name = name
        self.description = description
        self.urls = urls or []
        self.repos = repos or []
        self.pdfs = pdfs or []
        self.update = update
        self.async_mode = async_mode
        self.workers = workers
        self.output_dir = output_dir
        self.skip_enhance = skip_enhance
        self.skip_package = skip_package
        self.skip_install = skip_install
        self.global_mode = global_mode
        self.verbose = verbose
        self.smart_scrape = smart_scrape

        # Paths
        self.skill_output_dir = Path(output_dir) / name
        self.temp_config_dir = Path(output_dir) / f"{name}_temp"

        # Determine installation directory
        # Default: install to project root's .iflow/skills directory
        # Global: install to ~/.iflow/skills/ (when --global flag is used)
        if global_mode:
            self.install_dir = Path.home() / ".iflow" / "skills" / name
        else:
            # Find project root (directory with .git or .iflow folder)
            current_dir = Path.cwd()
            project_root = current_dir

            # Search upwards for .git or .iflow directory
            for parent in [current_dir] + list(current_dir.parents):
                if (parent / ".git").exists() or (parent / ".iflow").exists():
                    project_root = parent
                    break

            self.install_dir = project_root / ".iflow" / "skills" / name

    def log(self, message: str, level: str = "INFO") -> None:
        """Log message to console"""
        if level == "ERROR":
            print(f"[ERROR] {message}")
        elif level == "WARNING":
            print(f"[WARNING] {message}")
        elif level == "SUCCESS":
            print(f"[SUCCESS] {message}")
        else:
            print(f"[INFO] {message}")

    def check_skill_seekers_installed(self) -> bool:
        """Check if Skill_Seekers is installed"""
        try:
            result = subprocess.run(
                ["skill-seekers", "--version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode == 0:
                self.log(f"Skill_Seekers found: {result.stdout.strip()}")
                return True
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass

        self.log("Skill_Seekers not found. Installing...", "WARNING")
        try:
            subprocess.run(
                [sys.executable, "-m", "pip", "install", "skill-seekers"],
                check=True,
                capture_output=True if not self.verbose else None
            )
            self.log("Skill_Seekers installed successfully", "SUCCESS")
            return True
        except subprocess.CalledProcessError as e:
            self.log(f"Failed to install Skill_Seekers: {e}", "ERROR")
            return False

    def validate_inputs(self) -> bool:
        """Validate input parameters"""
        if not self.urls and not self.repos and not self.pdfs:
            self.log("At least one content source (--urls, --repos, or --pdfs) is required", "ERROR")
            return False

        if not self.name or not self.description:
            self.log("Both --name and --description are required", "ERROR")
            return False

        # Validate URLs
        for url in self.urls:
            if not url.startswith(("http://", "https://")):
                self.log(f"Invalid URL: {url}", "ERROR")
                return False

        # Validate repos
        for repo in self.repos:
            if "/" not in repo or repo.count("/") != 1:
                self.log(f"Invalid repo format (expected owner/repo): {repo}", "ERROR")
                return False

        # Validate PDFs
        for pdf in self.pdfs:
            if not Path(pdf).exists():
                self.log(f"PDF file not found: {pdf}", "ERROR")
                return False

        return True

    def create_unified_config(self) -> Path:
        """Create unified config for multiple sources"""
        self.temp_config_dir.mkdir(parents=True, exist_ok=True)
        config_file = self.temp_config_dir / f"{self.name}_unified.json"

        config = {
            "name": self.name,
            "description": self.description,
            "merge_mode": "rule-based",
            "sources": []
        }

        # Add documentation sources
        for url in self.urls:
            config["sources"].append({
                "type": "documentation",
                "base_url": url,
                "extract_api": True,
                "max_pages": 500
            })

        # Add GitHub sources
        for repo in self.repos:
            config["sources"].append({
                "type": "github",
                "repo": repo,
                "include_code": True,
                "code_analysis_depth": "surface"
            })

        # Add PDF sources
        for pdf in self.pdfs:
            config["sources"].append({
                "type": "pdf",
                "pdf_path": str(Path(pdf).absolute()),
                "extract_tables": True
            })

        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)

        self.log(f"Created unified config: {config_file}")
        return config_file

    def smart_scrape_documentation(self, url: str) -> bool:
        """Scrape documentation using smart path-aware crawler"""
        self.log(f"Smart scraping documentation: {url}")

        # Path to smart scraper
        script_dir = Path(__file__).parent
        smart_scraper = script_dir / "smart_scraper.py"

        if not smart_scraper.exists():
            self.log(f"Smart scraper not found: {smart_scraper}", "ERROR")
            return False

        # Run smart scraper with improved settings for better sibling discovery
        cmd = [
            sys.executable,
            str(smart_scraper),
            "--url", url,
            "--skill-name", self.name,  # Use the specified skill name
            "--description", self.description,  # Use the specified description
            "--output", str(self.output_dir),
            "--max-hops", "3",
            "--max-pages", "200",  # Increased from 100 to capture more sibling pages
            "--rate-limit", str(1.0 / self.workers) if self.workers > 0 else "0.5"
        ]

        return self.run_command(cmd)

    def is_documentation_site(self, url: str) -> bool:
        """Detect if URL is a documentation site that would benefit from smart scraping"""
        parsed = urlparse(url)
        path_lower = parsed.path.lower()

        # Common documentation patterns
        doc_patterns = [
            '/docs/', '/doc/', '/documentation/', '/guide/', '/guides/',
            '/reference/', '/api/', '/tutorial/', '/tutorials/',
            '/manual/', '/handbook/', '/book/', '/learn/',
            '/syntax/', '/examples/', '/getting-started/', '/quickstart/'
        ]

        # Check if URL contains documentation patterns
        for pattern in doc_patterns:
            if pattern in path_lower:
                return True

        # Check if domain suggests documentation
        doc_domains = [
            'docs.', 'documentation.', 'developer.',
            'api.', 'reference.', 'guide.'
        ]

        for domain_pattern in doc_domains:
            if domain_pattern in parsed.netloc.lower():
                return True

        return False

    def scrape_documentation(self, url: str) -> bool:
        """Scrape documentation website"""
        self.log(f"Scraping documentation: {url}")

        cmd = [
            "skill-seekers", "scrape",
            "--url", url,
            "--name", self.name,
            "--description", self.description
        ]

        if self.async_mode:
            cmd.extend(["--async"])
            cmd.extend(["--workers", str(self.workers)])

        return self.run_command(cmd)

    def scrape_github(self, repo: str) -> bool:
        """Scrape GitHub repository"""
        self.log(f"Scraping GitHub repository: {repo}")

        cmd = [
            "skill-seekers", "github",
            "--repo", repo,
            "--name", self.name,
            "--description", self.description
        ]

        return self.run_command(cmd)

    def scrape_pdf(self, pdf_path: str) -> bool:
        """Scrape PDF document"""
        self.log(f"Extracting from PDF: {pdf_path}")

        cmd = [
            "skill-seekers", "pdf",
            "--pdf", pdf_path,
            "--name", self.name,
            "--description", self.description
        ]

        return self.run_command(cmd)

    def scrape_unified(self, config_file: Path) -> bool:
        """Scrape multiple sources using unified mode"""
        self.log("Scraping multiple sources (unified mode)")

        cmd = [
            "skill-seekers", "unified",
            "--config", str(config_file)
        ]

        return self.run_command(cmd)

    def enhance_skill(self) -> bool:
        """Enhance skill with AI"""
        if self.skip_enhance:
            self.log("Skipping AI enhancement", "WARNING")
            return True

        self.log("Enhancing skill with AI")

        cmd = [
            "skill-seekers", "enhance",
            str(self.skill_output_dir)
        ]

        return self.run_command(cmd)

    def fix_skill_md(self) -> bool:
        """Fix SKILL.md frontmatter with correct name and description, and enhance trigger keywords"""
        skill_md_path = self.skill_output_dir / "SKILL.md"

        if not skill_md_path.exists():
            self.log("SKILL.md not found, skipping fix", "WARNING")
            return True

        try:
            # Read current SKILL.md
            content = skill_md_path.read_text(encoding='utf-8')

            # Find and replace frontmatter
            lines = content.split('\n')
            new_lines = []
            in_frontmatter = False
            frontmatter_replaced = False
            when_to_use_section_found = False
            syntax_warning_added = False

            for i, line in enumerate(lines):
                if line.strip() == '---':
                    if not in_frontmatter:
                        # Start of frontmatter
                        in_frontmatter = True
                        new_lines.append('---')
                        new_lines.append(f'name: {self.name}')
                        new_lines.append(f'description: {self.description}')
                        frontmatter_replaced = True
                    else:
                        # End of frontmatter
                        in_frontmatter = False
                        new_lines.append('---')
                elif in_frontmatter:
                    # Skip existing frontmatter lines
                    continue
                elif '## When to Use This Skill' in line:
                    # Found the "When to Use This Skill" section
                    when_to_use_section_found = True
                    new_lines.append(line)
                    # Add enhanced trigger keywords and scenarios
                    new_lines.append('')
                    new_lines.append(f'This skill should be triggered when:')
                    new_lines.append(f'- User mentions "{self.name}" or "{self.name.replace("-", " ")}"')
                    new_lines.append(f'- User asks about {self.name} syntax, features, or examples')
                    new_lines.append(f'- User wants to create or modify {self.name} diagrams')
                    new_lines.append(f'- User needs help with {self.name} code or diagrams')
                    new_lines.append(f'- User mentions keywords related to {self.name}: {self._generate_trigger_keywords()}')
                    new_lines.append(f'- User asks about diagram types that {self.name} supports')
                    new_lines.append(f'- User needs to debug or fix {self.name} diagrams')
                    new_lines.append('')
                elif '## Quick Reference' in line and not syntax_warning_added:
                    # Add syntax warning before Quick Reference
                    syntax_warning_added = True
                    new_lines.append(line)
                    new_lines.append('')
                    new_lines.append('### ⚠️ Important Syntax Notes')
                    new_lines.append('')
                    new_lines.append('**Common Syntax Errors to Avoid:**')
                    new_lines.append('')
                    new_lines.append('1. **Never use `style` statements in mindmap** - Use `:::className` instead')
                    new_lines.append('   - ❌ Wrong: `style Node fill:#fff`')
                    new_lines.append('   - ✅ Right: `Node:::myClass`')
                    new_lines.append('')
                    new_lines.append('2. **Use `classDef` to define styles**')
                    new_lines.append('   ```mermaid')
                    new_lines.append('   mindmap')
                    new_lines.append('     Root:::rootStyle')
                    new_lines.append('       Child')
                    new_lines.append('')
                    new_lines.append('   classDef rootStyle fill:#3b82f6,stroke:#1e40af')
                    new_lines.append('   ```')
                    new_lines.append('')
                    new_lines.append('3. **Quote node names with spaces**')
                    new_lines.append('   - ❌ Wrong: `My Node`')
                    new_lines.append('   - ✅ Right: `"My Node"`')
                    new_lines.append('')
                    new_lines.append('4. **Use triple colons for classes**')
                    new_lines.append('   - ❌ Wrong: `class Node myClass`')
                    new_lines.append('   - ✅ Right: `Node:::myClass`')
                    new_lines.append('')
                    new_lines.append('5. **Always use proper indentation**')
                    new_lines.append('   - Use consistent indentation (2 or 4 spaces)')
                    new_lines.append('   - Child nodes must be indented more than parent nodes')
                    new_lines.append('')
                    # Skip the next line (which is "### Common Patterns")
                    continue
                elif when_to_use_section_found and line.strip().startswith('##'):
                    # End of "When to Use This Skill" section
                    when_to_use_section_found = False
                    new_lines.append(line)
                elif not when_to_use_section_found:
                    # Keep other lines as is
                    new_lines.append(line)

            # If no frontmatter was found, add it at the beginning
            if not frontmatter_replaced:
                new_lines.insert(0, '---')
                new_lines.insert(1, f'name: {self.name}')
                new_lines.insert(2, f'description: {self.description}')
                new_lines.insert(3, '---')

            # Write fixed content
            skill_md_path.write_text('\n'.join(new_lines), encoding='utf-8')
            self.log(f"Fixed SKILL.md frontmatter and enhanced trigger keywords: name={self.name}", "SUCCESS")
            return True

        except Exception as e:
            self.log(f"Failed to fix SKILL.md: {e}", "ERROR")
            return False

    def _generate_trigger_keywords(self) -> str:
        """Generate trigger keywords based on skill name and description"""
        keywords = []

        # Extract keywords from skill name
        name_parts = self.name.replace('-', ' ').split()
        keywords.extend(name_parts)

        # Extract keywords from description
        desc_lower = self.description.lower()
        if 'flowchart' in desc_lower:
            keywords.append('flowchart')
        if 'sequence' in desc_lower:
            keywords.append('sequence diagram')
        if 'gantt' in desc_lower:
            keywords.append('gantt chart')
        if 'class' in desc_lower:
            keywords.append('class diagram')
        if 'state' in desc_lower:
            keywords.append('state diagram')
        if 'diagram' in desc_lower:
            keywords.append('diagram')

        # Remove duplicates and limit to 5 keywords
        keywords = list(dict.fromkeys(keywords))[:5]

        return ', '.join(keywords)

    def package_skill(self) -> bool:
        """Package skill into .skill file"""
        if self.skip_package:
            self.log("Skipping packaging", "WARNING")
            return True

        self.log("Packaging skill")

        cmd = [
            "skill-seekers", "package",
            str(self.skill_output_dir),
            "--no-open"
        ]

        return self.run_command(cmd)

    def install_skill(self) -> bool:
        """Install skill to ~/.iflow/skills/"""
        if self.skip_install:
            self.log("Skipping installation", "WARNING")
            return True

        self.log(f"Installing skill to {self.install_dir}")

        # Validate skill output directory
        if not self.skill_output_dir.exists():
            self.log(f"Skill output directory not found: {self.skill_output_dir}", "ERROR")
            self.log(f"Please check if the scraping and packaging steps completed successfully", "ERROR")
            return False

        # Create installation directory
        try:
            self.install_dir.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            self.log(f"Failed to create installation directory: {e}", "ERROR")
            return False

        # Copy skill files
        files_copied = 0
        dirs_copied = 0

        try:
            for item in self.skill_output_dir.iterdir():
                dest = self.install_dir / item.name

                if item.is_file() and not item.suffix == ".zip":
                    if self.update and dest.exists():
                        self.log(f"Updating existing file: {item.name}")
                    shutil.copy2(item, dest)
                    files_copied += 1
                elif item.is_dir():
                    if dest.exists():
                        self.log(f"Removing existing directory: {item.name}")
                        shutil.rmtree(dest)
                    shutil.copytree(item, dest)
                    dirs_copied += 1

            self.log(f"Installation summary: {files_copied} files, {dirs_copied} directories copied")
            self.log(f"Skill installed to: {self.install_dir}", "SUCCESS")

            # Verify installation
            skill_md = self.install_dir / "SKILL.md"
            if not skill_md.exists():
                self.log("Warning: SKILL.md not found in installed skill", "WARNING")

            return True

        except Exception as e:
            self.log(f"Failed to install skill: {e}", "ERROR")
            import traceback
            self.log(traceback.format_exc(), "ERROR")
            return False

    def run_command(self, cmd: List[str]) -> bool:
        """Run a command and return success status"""
        try:
            self.log(f"Running: {' '.join(cmd)}")

            # Set encoding to UTF-8 for Windows compatibility
            encoding = 'utf-8' if sys.platform == 'win32' else None
            errors = 'replace' if sys.platform == 'win32' else None

            result = subprocess.run(
                cmd,
                capture_output=not self.verbose,
                text=True,
                encoding=encoding,
                errors=errors,
                timeout=3600  # 1 hour timeout
            )

            if result.returncode != 0:
                if not self.verbose:
                    self.log(f"Command failed: {result.stderr}", "ERROR")
                return False

            return True

        except subprocess.TimeoutExpired:
            self.log("Command timed out", "ERROR")
            return False
        except Exception as e:
            self.log(f"Command failed: {e}", "ERROR")
            return False

    def generate(self) -> bool:
        """Main generation workflow"""
        self.log(f"{'=' * 60}")
        self.log(f"Generating skill: {self.name}")
        self.log(f"{'=' * 60}")

        # Check Skill_Seekers installation
        if not self.check_skill_seekers_installed():
            return False

        # Validate inputs
        if not self.validate_inputs():
            return False

        # Determine scraping strategy
        total_sources = len(self.urls) + len(self.repos) + len(self.pdfs)

        if total_sources > 1:
            # Use unified mode for multiple sources
            config_file = self.create_unified_config()
            if not self.scrape_unified(config_file):
                return False
        else:
            # Use single-source mode
            if self.urls:
                # Auto-detect if we should use smart scraper
                use_smart = self.smart_scrape or self.is_documentation_site(self.urls[0])

                if use_smart:
                    self.log(f"Detected documentation site, using smart scraper for better sibling page discovery")
                    if not self.smart_scrape_documentation(self.urls[0]):
                        return False
                else:
                    if not self.scrape_documentation(self.urls[0]):
                        return False
            elif self.repos:
                if not self.scrape_github(self.repos[0]):
                    return False
            elif self.pdfs:
                if not self.scrape_pdf(self.pdfs[0]):
                    return False

        # Enhance skill
        if not self.enhance_skill():
            return False

        # Fix SKILL.md frontmatter
        if not self.fix_skill_md():
            return False

        # Package skill
        if not self.package_skill():
            return False

        # Install skill
        if not self.install_skill():
            return False

        self.log(f"{'=' * 60}")
        self.log(f"Skill generation completed successfully!", "SUCCESS")
        self.log(f"{'=' * 60}")
        self.log(f"Skill location: {self.install_dir}")
        self.log(f"Skill name: {self.name}")
        self.log(f"Description: {self.description}")

        return True


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments"""
    parser = argparse.ArgumentParser(
        description="Generate Claude skills from content sources using Skill_Seekers",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate skill from documentation
  python generate_skill.py --name react --description "React framework" --urls https://react.dev

  # Generate skill from GitHub
  python generate_skill.py --name typescript --repos microsoft/TypeScript

  # Generate skill from PDF
  python generate_skill.py --name manual --pdfs docs/manual.pdf

  # Generate skill from multiple sources
  python generate_skill.py --name my-framework --urls https://docs.com --repos owner/repo

  # Update existing skill
  python generate_skill.py --name react --update --urls https://new-docs.com
        """
    )

    # Required parameters
    parser.add_argument(
        "--name",
        required=True,
        help="Name of the skill to generate"
    )
    parser.add_argument(
        "--description",
        required=True,
        help="Description of what the skill does and when to trigger it"
    )

    # Content sources (at least one required)
    parser.add_argument(
        "--urls",
        help="Comma-separated list of documentation website URLs"
    )
    parser.add_argument(
        "--repos",
        help="Comma-separated list of GitHub repositories (format: owner/repo)"
    )
    parser.add_argument(
        "--pdfs",
        help="Comma-separated list of PDF file paths"
    )

    # Optional parameters
    parser.add_argument(
        "--update",
        action="store_true",
        help="Update an existing skill instead of creating a new one"
    )
    parser.add_argument(
        "--async",
        dest="async_mode",
        action="store_true",
        default=True,
        help="Enable async scraping mode (default: True)"
    )
    parser.add_argument(
        "--no-async",
        action="store_false",
        dest="async_mode",
        help="Disable async scraping mode"
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=4,
        help="Number of async workers (default: 4)"
    )
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Output directory for generated skill (default: output/)"
    )
    parser.add_argument(
        "--skip-enhance",
        action="store_true",
        help="Skip AI enhancement step (not recommended)"
    )
    parser.add_argument(
        "--skip-package",
        action="store_true",
        help="Skip packaging step (keeps raw output)"
    )
    parser.add_argument(
        "--skip-install",
        action="store_true",
        help="Skip installation to .iflow/skills/"
    )
    parser.add_argument(
        "--global",
        dest="global_mode",
        action="store_true",
        help="Install skill to global ~/.iflow/skills/ directory (default: install to project root's .iflow/skills/)"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )
    parser.add_argument(
        "--smart-scrape",
        action="store_true",
        help="Use smart path-aware crawler (limits to same path level and max 3 hops)"
    )

    return parser.parse_args()


def main() -> int:
    """Main entry point"""
    args = parse_args()

    # Parse comma-separated lists
    urls = [url.strip() for url in args.urls.split(",")] if args.urls else []
    repos = [repo.strip() for repo in args.repos.split(",")] if args.repos else []
    pdfs = [pdf.strip() for pdf in args.pdfs.split(",")] if args.pdfs else []

    # Create generator
    generator = SkillGenerator(
        name=args.name,
        description=args.description,
        urls=urls,
        repos=repos,
        pdfs=pdfs,
        update=args.update,
        async_mode=args.async_mode,
        workers=args.workers,
        output_dir=args.output_dir,
        skip_enhance=args.skip_enhance,
        skip_package=args.skip_package,
        skip_install=args.skip_install,
        global_mode=args.global_mode,
        verbose=args.verbose,
        smart_scrape=args.smart_scrape
    )

    # Generate skill
    if generator.generate():
        return 0
    else:
        return 1


if __name__ == "__main__":
    sys.exit(main())