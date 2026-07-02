# Medium to Dev.to Migration Tool

This project provides an automated, lightweight tool to migrate your Medium articles (stored as local Markdown files with YAML front matter) directly to [Dev.to](https://dev.to) as unpublished drafts using the Dev.to API.

---

## 🚀 How It Works & Why It is Effective

Migrating articles manually between blogging platforms is tedious and prone to errors. This tool provides a highly effective solution by addressing four key aspects of cross-platform publishing:

1. **Automated Migration in Seconds**
   Instead of copy-pasting title-by-title and body content from Medium to Dev.to and rebuilding tags, the python script `migrate_to_devto.py` parses local Markdown files and pushes them directly to the Dev.to API, creating draft versions instantly.

2. **SEO Protection (Canonical URLs)**
   Search engines penalize duplicate content unless the canonical source is explicitly defined. This tool reads the `canonical_url` from each article's front matter and registers it with Dev.to. This tells search engines (like Google) that your Medium article is the original source, boosting your search relevance without hurting your SEO footprint.

3. **Human-in-the-Loop Validation (Drafts Only)**
   The tool publishes articles strictly as **unpublished drafts** (`published: false`). This guarantees that you can preview the formatting, ensure code blocks look correct, and fix formatting or images in the Dev.to editor before making them public.

4. **Offline Markdown Archive**
   By storing your articles locally in standard Markdown, you establish an offline, platform-independent archive of your content. You own your words and can easily publish them to other platforms in the future.

---

## 📁 Repository Structure

*   [migrate_to_devto.py](file:///Users/dushyantpc/Drive%20D/Projects/MediumToDev_to/migrate_to_devto.py) — The migration script that loads credentials, parses front matter, and publishes drafts to Dev.to.
*   [article1_turn_server.md](file:///Users/dushyantpc/Drive%20D/Projects/MediumToDev_to/article1_turn_server.md) — Article: *"Building a Reliable TURN Server on Azure for Scalable WebRTC Applications"*
*   [article2_ai_tools.md](file:///Users/dushyantpc/Drive%20D/Projects/MediumToDev_to/article2_ai_tools.md) — Article: *"The Top AI Tools to Boost Your Productivity in 2025"*
*   `.env` (git-ignored) — Contains your confidential Dev.to API key.

---

## 🛠️ Setup & Usage

### 1. Install Dependencies
This project requires Python 3 and the `requests` and `pyyaml` packages. Install them via pip:
```bash
pip install requests pyyaml
```

### 2. Configure Your API Key
Create a `.env` file in the root of the project (this is automatically ignored by git to keep your key secure) and add your Dev.to API key:
```env
DEVTO_API_KEY="your_actual_dev_to_api_key"
```

*Alternatively, you can export the environment variable directly in your terminal:*
```bash
export DEVTO_API_KEY="your_actual_dev_to_api_key"
```

### 3. Run the Migration
Execute the migration script:
```bash
python migrate_to_devto.py
```

The script will process each Markdown file in `ARTICLE_FILES`, and print a direct edit URL for the created draft on Dev.to.

