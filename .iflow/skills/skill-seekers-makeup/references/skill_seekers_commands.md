# Skill_Seekers Commands Reference

This document provides detailed reference information for all Skill_Seekers commands used by the skill-seekers-makeup skill.

## Installation

```bash
# Install from PyPI
pip install skill-seekers

# Install from source
cd /path/to/Skill_Seekers
pip install -e .

# Verify installation
skill-seekers --version
```

## Common Commands

### scrape - Scrape Documentation Website

Scrapes documentation websites and generates Claude skills.

**Basic Usage:**
```bash
skill-seekers scrape --config configs/react.json
```

**Quick Mode:**
```bash
skill-seekers scrape \
  --name react \
  --url https://react.dev/ \
  --description "React framework for UIs"
```

**Parameters:**
- `--config <file>`: Config JSON file path
- `--name <name>`: Skill name
- `--url <url>`: Documentation URL
- `--description <text>`: Skill description
- `--skip-scrape`: Skip scraping, use cached data
- `--enhance`: AI enhancement (API-based)
- `--enhance-local`: AI enhancement (local, no API key)
- `--dry-run`: Preview without executing
- `--async`: Use async scraping (2-3x faster)
- `--workers <n>`: Number of async workers (default: 4)

**Examples:**
```bash
# Async mode with 8 workers
skill-seekers scrape \
  --config configs/react.json \
  --async \
  --workers 8

# With local AI enhancement
skill-seekers scrape \
  --name my-framework \
  --url https://docs.myframework.com \
  --description "My framework documentation" \
  --enhance-local
```

### github - Scrape GitHub Repository

Scrapes GitHub repositories and extracts code, documentation, and metadata.

**Basic Usage:**
```bash
skill-seekers github --repo facebook/react
```

**With Config:**
```bash
skill-seekers github --config configs/react_github.json
```

**Parameters:**
- `--config <file>`: Config JSON file path
- `--repo <owner/repo>`: GitHub repository (format: owner/repo)
- `--name <name>`: Skill name
- `--description <text>`: Skill description
- `--enhance`: AI enhancement (API-based)
- `--enhance-local`: AI enhancement (local, no API key)
- `--api-key <key>`: Anthropic API key for enhancement

**Examples:**
```bash
# Scrape TypeScript repository
skill-seekers github \
  --repo microsoft/TypeScript \
  --name typescript \
  --description "TypeScript programming language"

# With authentication (higher rate limits)
export GITHUB_TOKEN=ghp_your_token_here
skill-seekers github --repo django/django --enhance-local
```

### pdf - Extract from PDF File

Extracts content from PDF documents and generates skills.

**Basic Usage:**
```bash
skill-seekers pdf --pdf docs/manual.pdf --name myskill
```

**Advanced Features:**
```bash
skill-seekers pdf \
  --pdf docs/manual.pdf \
  --name myskill \
  --extract-tables \
  --parallel \
  --workers 8
```

**Parameters:**
- `--config <file>`: Config JSON file path
- `--pdf <path>`: PDF file path
- `--name <name>`: Skill name
- `--description <text>`: Skill description
- `--from-json <path>`: Build from extracted JSON

**Advanced Options (via config):**
- `extract_tables`: Extract complex tables
- `parallel`: Enable parallel processing (3x faster)
- `workers`: Number of CPU cores to use
- `ocr`: Enable OCR for scanned PDFs
- `password`: Password for encrypted PDFs

**Examples:**
```bash
# Scanned PDF with OCR
skill-seekers pdf \
  --pdf docs/scanned.pdf \
  --name scanned-doc \
  --ocr

# Password-protected PDF
skill-seekers pdf \
  --pdf docs/encrypted.pdf \
  --name secure-doc \
  --password mypassword
```

### unified - Multi-Source Scraping

Combines multiple sources (documentation + GitHub + PDF) into one unified skill.

**Basic Usage:**
```bash
skill-seekers unified --config configs/react_unified.json
```

**Parameters:**
- `--config <file>`: Unified config JSON file (required)
- `--merge-mode <mode>`: Merge mode (rule-based, claude-enhanced)
- `--dry-run`: Preview without executing

**Config Structure:**
```json
{
  "name": "my-framework",
  "description": "Complete framework knowledge",
  "merge_mode": "rule-based",
  "sources": [
    {
      "type": "documentation",
      "base_url": "https://docs.myframework.com/",
      "extract_api": true,
      "max_pages": 200
    },
    {
      "type": "github",
      "repo": "owner/myframework",
      "include_code": true,
      "code_analysis_depth": "surface"
    },
    {
      "type": "pdf",
      "pdf_path": "/path/to/manual.pdf",
      "extract_tables": true
    }
  ]
}
```

**Examples:**
```bash
# Use existing unified config
skill-seekers unified --config configs/react_unified.json

# With AI-powered conflict resolution
skill-seekers unified \
  --config configs/django_unified.json \
  --merge-mode claude-enhanced
```

### enhance - AI-Powered Enhancement

Enhances SKILL.md using AI to extract best examples and key concepts.

**Basic Usage:**
```bash
skill-seekers enhance output/react/
```

**Parameters:**
- `skill_directory`: Skill directory path (required)

**How it works:**
- Analyzes scraped documentation
- Extracts best practices and patterns
- Creates comprehensive examples
- Improves documentation quality
- **Note:** Uses Claude Code (local, no API costs)

**Examples:**
```bash
# Enhance React skill
skill-seekers enhance output/react/

# Enhance Django skill
skill-seekers enhance output/django/
```

### package - Package Skill

Packages a skill directory into a .skill file for distribution.

**Basic Usage:**
```bash
skill-seekers package output/react/
```

**Parameters:**
- `skill_directory`: Skill directory path (required)
- `--no-open`: Don't open output folder after packaging
- `--upload`: Auto-upload to Claude after packaging

**Examples:**
```bash
# Package without opening folder
skill-seekers package output/react/ --no-open

# Package and upload to Claude
skill-seekers package output/react/ --upload
```

### upload - Upload to Claude

Uploads a .skill file to Claude via Anthropic API.

**Basic Usage:**
```bash
skill-seekers upload output/react.skill
```

**Parameters:**
- `zip_file`: .skill file to upload (required)
- `--api-key <key>`: Anthropic API key

**Setup:**
```bash
# Set API key
export ANTHROPIC_API_KEY=sk-ant-your-key-here

# Upload skill
skill-seekers upload output/react.skill
```

### estimate - Estimate Page Count

Estimates total pages for documentation scraping before starting.

**Basic Usage:**
```bash
skill-seekers estimate configs/react.json
```

**Parameters:**
- `config`: Config JSON file (required)
- `--max-discovery <n>`: Max pages to discover

**Examples:**
```bash
# Estimate with custom discovery limit
skill-seekers estimate configs/godot.json --max-discovery 1000
```

### install-agent - Install to AI Agent

Installs a skill to AI agent directories (Claude, Cursor, VS Code, etc.).

**Basic Usage:**
```bash
skill-seekers install-agent output/react/ --agent cursor
```

**Parameters:**
- `skill_directory`: Skill directory path (required)
- `--agent <name>`: Agent name (required)
  - Options: claude, cursor, vscode, amp, goose, opencode, all
- `--force`: Overwrite existing installation
- `--dry-run`: Preview without installing

**Supported Agents:**
- **Claude Code**: `~/.claude/skills/`
- **Cursor**: `.cursor/skills/`
- **VS Code / Copilot**: `.github/skills/`
- **Amp**: `~/.amp/skills/`
- **Goose**: `~/.config/goose/skills/`
- **OpenCode**: `~/.opencode/skills/`
- **Letta**: `~/.letta/skills/`
- **Aide**: `~/.aide/skills/`
- **Windsurf**: `~/.windsurf/skills/`
- **Neovate Code**: `~/.neovate/skills/`

**Examples:**
```bash
# Install to Cursor
skill-seekers install-agent output/react/ --agent cursor

# Install to all agents
skill-seekers install-agent output/react/ --agent all

# Force overwrite
skill-seekers install-agent output/react/ --agent claude --force
```

### install - Complete Workflow

One-command installation: fetch → scrape → enhance → package → upload.

**Basic Usage:**
```bash
skill-seekers install --config react
```

**Parameters:**
- `--config <name|path>`: Config name or path (required)
- `--destination <path>`: Output directory (default: output/)
- `--no-upload`: Skip automatic upload to Claude
- `--unlimited`: Remove page limits during scraping
- `--dry-run`: Preview workflow without executing

**Examples:**
```bash
# Install React skill (auto-uploads)
skill-seekers install --config react

# Install without uploading
skill-seekers install --config django --no-upload

# Unlimited scraping
skill-seekers install --config godot --unlimited

# Preview workflow
skill-seekers install --config react --dry-run
```

## Configuration Files

### Documentation Config (scrape)

```json
{
  "name": "react",
  "description": "React framework for building user interfaces",
  "base_url": "https://react.dev/",
  "start_url": "https://react.dev/learn",
  "max_pages": 500,
  "async": true,
  "workers": 8,
  "categories": {
    "Getting Started": ["https://react.dev/learn"],
    "API Reference": ["https://react.dev/reference/react"],
    "Hooks": ["https://react.dev/reference/react"]
  }
}
```

### GitHub Config (github)

```json
{
  "name": "typescript",
  "description": "TypeScript programming language",
  "repo": "microsoft/TypeScript",
  "include_code": true,
  "code_analysis_depth": "deep",
  "include_issues": true,
  "max_issues": 100,
  "include_changelog": true,
  "include_releases": true
}
```

### PDF Config (pdf)

```json
{
  "name": "manual",
  "description": "Product manual documentation",
  "pdf_path": "/path/to/manual.pdf",
  "extract_options": {
    "chunk_size": 10,
    "min_quality": 5.0,
    "extract_images": true,
    "extract_tables": true,
    "ocr": false
  }
}
```

### Unified Config (unified)

```json
{
  "name": "my-framework",
  "description": "Complete framework knowledge from docs + code",
  "merge_mode": "rule-based",
  "sources": [
    {
      "type": "documentation",
      "base_url": "https://docs.myframework.com/",
      "extract_api": true,
      "max_pages": 200
    },
    {
      "type": "github",
      "repo": "owner/myframework",
      "include_code": true,
      "code_analysis_depth": "surface"
    }
  ]
}
```

## Performance Tips

### Async Mode

Enable async mode for 2-3x faster scraping:

```bash
skill-seekers scrape --config configs/react.json --async --workers 8
```

### Caching

Skill_Seekers automatically caches scraped data. Re-run commands to use cached data:

```bash
# First run: scrapes and caches
skill-seekers scrape --config configs/react.json

# Second run: uses cache (much faster)
skill-seekers scrape --config configs/react.json
```

### Parallel PDF Processing

For large PDFs, use parallel processing:

```json
{
  "extract_options": {
    "parallel": true,
    "workers": 8
  }
}
```

## Troubleshooting

### GitHub Rate Limiting

Set GitHub token for higher rate limits:

```bash
export GITHUB_TOKEN=ghp_your_token_here
skill-seekers github --repo owner/repo
```

### Enhancement Fails

Ensure Claude Code is available:

```bash
# Check Claude Code installation
claude --version

# Use local enhancement
skill-seekers scrape --config configs/react.json --enhance-local
```

### Async Mode Issues

If async mode fails, try without it:

```bash
skill-seekers scrape --config configs/react.json --no-async
```

### Large Documentation

For 10K+ page documentation:

```bash
# Estimate first
skill-seekers estimate configs/large-docs.json

# Use async with many workers
skill-seekers scrape --config configs/large-docs.json --async --workers 16
```

## Environment Variables

- `ANTHROPIC_API_KEY`: Anthropic API key for enhancement and upload
- `GITHUB_TOKEN`: GitHub token for higher rate limits
- `GITLAB_TOKEN`: GitLab token for private repos
- `BITBUCKET_TOKEN`: Bitbucket token for private repos
- `SKILL_SEEKERS_CACHE_DIR`: Custom cache directory (default: ~/.skill-seekers/cache/)

## Output Structure

Generated skills follow this structure:

```
output/<skill-name>/
├── SKILL.md              # Main skill file
├── api/                  # API documentation
├── guides/               # User guides
├── examples/             # Code examples
├── reference/            # Reference docs
└── assets/               # Images, diagrams
```

## generate_skill.py - Skill 生成脚本

`generate_skill.py` 是 skill-seekers-makeup 提供的便捷脚本，用于自动化生成 Claude skills。

### Basic Usage

```bash
# Generate skill from documentation
python scripts/generate_skill.py \
  --name react \
  --description "React framework" \
  --urls https://react.dev

# Generate skill from GitHub repository
python scripts/generate_skill.py \
  --name typescript \
  --description "TypeScript programming language" \
  --repos microsoft/TypeScript

# Generate skill from PDF documents
python scripts/generate_skill.py \
  --name manual \
  --description "Product manual" \
  --pdfs docs/manual.pdf

# Generate skill from multiple sources
python scripts/generate_skill.py \
  --name my-framework \
  --description "Complete framework knowledge" \
  --urls https://docs.myframework.com \
  --repos owner/myframework \
  --pdfs docs/advanced.pdf

# Generate skill with smart scraper
python scripts/generate_skill.py \
  --name iflow-cli \
  --description "iFlow CLI documentation" \
  --urls https://platform.iflow.cn/cli/quickstart \
  --smart-scrape

# Update existing skill
python scripts/generate_skill.py \
  --name react \
  --update \
  --urls https://new-docs.com \
  --repos facebook/react
```

### Parameters

#### Required Parameters

- `--name <name>`: Skill name (used for installation path)
- `--description <text>`: Description of what the skill does and when to trigger it

#### Content Sources (at least one required)

- `--urls <url1,url2,...>`: Comma-separated list of documentation website URLs
- `--repos <repo1,repo2,...>`: Comma-separated list of GitHub repositories (format: owner/repo)
- `--pdfs <pdf1,pdf2,...>`: Comma-separated list of PDF file paths

#### Optional Parameters

- `--update`: Update an existing skill instead of creating a new one
- `--async`: Enable async scraping mode for faster processing (2-3x speedup)
- `--no-async`: Disable async scraping mode
- `--workers <n>`: Number of async workers (default: 4)
- `--output-dir <path>`: Output directory for generated skill (default: output/)
- `--skip-enhance`: Skip AI enhancement step (not recommended)
- `--skip-package`: Skip packaging step (keeps raw output)
- `--skip-install`: Skip installation to ~/.iflow/skills/
- `--verbose`: Enable verbose logging
- `--smart-scrape`: Use smart path-aware crawler (limits to same path level and max 3 hops)

### Smart Scraper Mode

When using `--smart-scrape`, the script uses an intelligent crawler that:

**Features:**
- **Same site only**: Only crawls URLs within the same domain as the entry URL
- **Path-aware**: Only crawls URLs at the same path level or deeper than the entry URL
- **Hop limit**: Limits crawling to max 3 hops from the entry URL
- **Smart filtering**: Automatically skips file downloads, login pages, and other non-content pages

**Example:**
```
Entry URL: https://www.example.com/docs/api

✅ Allowed:
- https://www.example.com/docs/changelog (same level)
- https://www.example.com/docs/api/abc (deeper level)
- https://www.example.com/docs/protocol/def (same level's subpath)

❌ Not allowed:
- https://www.anotherexample.com (different host)
- https://www.example.com/ (higher level)
- https://www.example.com/blogs (different path)
```

**Usage:**
```bash
python scripts/generate_skill.py \
  --name my-docs \
  --description "API documentation" \
  --urls https://www.example.com/docs/api \
  --smart-scrape
```

**See also:** `scripts/SMART_SCRAPER_README.md` for detailed smart scraper documentation.

### Workflow

The script executes the following steps automatically:

1. **Check Skill_Seekers installation**: Installs if not present
2. **Validate inputs**: Checks required parameters and content sources
3. **Determine scraping strategy**:
   - Single source: Uses appropriate scraper (documentation, GitHub, or PDF)
   - Multiple sources: Uses unified mode
4. **Scrape content**: Extracts content from specified sources
5. **Enhance skill**: Uses AI to improve documentation quality
6. **Package skill**: Creates .skill file for distribution
7. **Install skill**: Installs to ~/.iflow/skills/<skill-name>/

### Output Structure

Generated skills follow this structure:

```
output/<skill-name>/
├── SKILL.md              # Main skill file
├── api/                  # API documentation
├── guides/               # User guides
├── examples/             # Code examples
├── reference/            # Reference docs
└── assets/               # Images, diagrams
```

### Installation Location

Skills are automatically installed to:
```
~/.iflow/skills/<skill-name>/
```

### Examples

#### Example 1: React Skill with Async Mode

```bash
python scripts/generate_skill.py \
  --name react \
  --description "React framework for building user interfaces" \
  --urls https://react.dev \
  --async \
  --workers 8
```

#### Example 2: Django Skill with GitHub

```bash
python scripts/generate_skill.py \
  --name django \
  --description "Django web framework" \
  --urls https://docs.djangoproject.com \
  --repos django/django \
  --async
```

#### Example 3: PDF-Based Skill

```bash
python scripts/generate_skill.py \
  --name api-reference \
  --description "REST API reference documentation" \
  --pdfs docs/api-reference.pdf
```

#### Example 4: Multi-Source Skill

```bash
python scripts/generate_skill.py \
  --name godot \
  --description "Godot game engine" \
  --urls https://docs.godotengine.org \
  --repos godotengine/godot \
  --pdfs docs/godot-manual.pdf \
  --async \
  --workers 8
```

#### Example 5: Smart Scraper for Specific Documentation

```bash
python scripts/generate_skill.py \
  --name api-docs \
  --description "API documentation with smart scraping" \
  --urls https://api.example.com/docs \
  --smart-scrape \
  --max-hops 3 \
  --max-pages 100
```

### Troubleshooting

#### Skill_Seekers Not Found

If you get "command not found: skill-seekers":

```bash
# Install Skill_Seekers
pip install skill-seekers

# Or install from source
cd /path/to/Skill_Seekers
pip install -e .
```

#### Smart Scraper Issues

If smart scraping fails:

```bash
# Try without smart scrape mode
python scripts/generate_skill.py \
  --name my-skill \
  --urls https://docs.com \
  # (omit --smart-scrape)

# Or use traditional scraper with async
python scripts/generate_skill.py \
  --name my-skill \
  --urls https://docs.com \
  --async \
  --workers 4
```

#### Enhancement Fails

If AI enhancement fails:

```bash
# Check Claude Code is available
claude --version

# Or skip enhancement (not recommended)
python scripts/generate_skill.py \
  --name my-skill \
  --urls https://docs.com \
  --skip-enhance
```

### Best Practices

1. **Always provide a clear description** that includes when to trigger the skill
2. **Use smart-scrape for specific documentation** to avoid crawling unrelated content
3. **Use async mode for large documentation** to speed up processing
4. **Combine multiple sources** when possible for comprehensive coverage
5. **Test generated skills** before deployment
6. **Keep skill names descriptive and unique**
7. **Update skills regularly** when documentation changes

## Additional Resources

- [Skill_Seekers GitHub](https://github.com/yusufkaraaslan/Skill_Seekers)
- [Skill_Seekers README](https://github.com/yusufkaraaslan/Skill_Seekers#readme)
- [Claude Skills Documentation](https://www.anthropic.com/news/skills)
- [Smart Scraper Documentation](../scripts/SMART_SCRAPER_README.md)