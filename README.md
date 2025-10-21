# Backlinker - 3k Url Backlink Generator

A simple Python script to generate backlinks for your website.

## Description

This script reads a list of URLs from a JSON file, replaces a placeholder domain with your specified domain, and sends GET requests to the updated URLs. This can be useful for SEO purposes.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/h4cklinker/Backlinker.git
   cd Backlinker
   ```

2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

To run the script, use the following command:

```bash
python src/backlinker.py yoursite.com
```

Replace `yoursite.com` with the domain you want to generate backlinks for.

## Configuration

You can change the placeholder URL in the `config.ini` file. The default is `h4link.duckdns.org`.

## Project Structure

- `src/backlinker.py`: The main Python script.
- `data/urlbacklinks.json`: A JSON file containing the list of backlink URLs.
- `config.ini`: The configuration file.
- `requirements.txt`: The list of Python dependencies.

![backlink](src1.png)
