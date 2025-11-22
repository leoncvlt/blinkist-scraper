# Setup Guide for Blinkist Scraper

## Quick Start

### 1. Install Dependencies

Choose one of the following methods:

**Option A: Using Poetry (recommended)**
```bash
poetry install --no-dev
```

**Option B: Using pip**
```bash
# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Credentials

**Create a `.env` file from the template:**

```bash
cp .env.example .env
```

**Edit the `.env` file and add your Blinkist credentials:**

```env
BLINKIST_EMAIL=your-email@example.com
BLINKIST_PASSWORD=your-password-here
```

**Important:** The `.env` file is automatically ignored by git and will not be committed.

### 3. Run the Scraper

Now you can run the scraper without providing credentials on the command line:

```bash
# Scrape a single book
python -m blinkistscraper --book "https://www.blinkist.com/en/books/atomic-habits"

# Scrape the daily free book
python -m blinkistscraper --daily-book

# Scrape all books (takes a long time!)
python -m blinkistscraper
```

## Alternative: Command Line Credentials

You can still provide credentials directly via command line:

```bash
python -m blinkistscraper your-email@example.com your-password
```

This will override any credentials in the `.env` file.

## Testing Your Setup

To test if everything is configured correctly:

```bash
# This should show your email from .env
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('Email:', os.getenv('BLINKIST_EMAIL'))"
```

## Recommended First Run

For your first test, scrape a single book to verify everything works:

```bash
python -m blinkistscraper --book "https://www.blinkist.com/en/books/the-lean-startup" --verbose
```

The `--verbose` flag will show detailed logging to help debug any issues.
