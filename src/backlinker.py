import json
import requests
import re
import sys
import argparse
import logging
import configparser
import os

# Get the absolute path of the script's directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Construct absolute paths to config and data files
CONFIG_PATH = os.path.join(SCRIPT_DIR, '..', 'config.ini')
DATA_PATH = os.path.join(SCRIPT_DIR, '..', 'data', 'urlbacklinks.json')


# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def get_config():
    """Reads configuration from config.ini."""
    config = configparser.ConfigParser()
    try:
        if not config.read(CONFIG_PATH):
            raise FileNotFoundError
        return config['DEFAULT']['PlaceholderURL']
    except (FileNotFoundError, KeyError):
        logging.error("config.ini not found or PlaceholderURL not set. Using default.")
        return "h4link.duckdns.org"

def main():
    """Main function to run the backlinker script."""
    print(r"""
            _ ____             _    _ _       _
           | |  _ \           | |  | (_)     | |
 _   _ _ __| | |_) | __ _  ___| | _| |_ _ __ | | _____ _ __
| | | | '__| |  _ < / _` |/ __| |/ / | | '_ \| |/ / _ \ '__|
| |_| | |  | | |_) | (_| | (__|   <| | | | | |   <  __/ |
 \__,_|_|  |_|____/ \__,_|\___|_|\_\_|_|_| |_|_|\_\___|_|
                                              H4-cklinker - wmdark.com
    """)

    parser = argparse.ArgumentParser(description="Backlinker - 3k Url Backlink Generator")
    parser.add_argument("site", help="The site to add backlinks to.")
    parser.add_argument("--test", help="Run in test mode, processing only the first 5 URLs.", action="store_true")
    args = parser.parse_args()
    site = args.site

    placeholder_url = get_config()

    try:
        with open(DATA_PATH, "r") as file:
            data = json.load(file)

            if args.test:
                data = data[:5]

            for backlink in data:
                url = backlink['url'].replace(placeholder_url, site)
                try:
                    r = requests.get(url, timeout=5).status_code
                except requests.exceptions.RequestException as e:
                    logging.warning(f"Request to {url} failed: {e}")
                    r = "time out"
                except KeyboardInterrupt:
                    logging.info("Exiting...")
                    sys.exit()

                domain_search = re.search(r'http:\/\/.*?\/', url)
                if domain_search:
                    domain = domain_search.group(0).replace("/", "").replace("http:", "")
                    print(f"{site} => Backlink Eklendi ==> {domain} status: {r}")
                else:
                    print(f"{site} => Backlink Eklendi ==> {url} status: {r}")

    except FileNotFoundError:
        logging.error(f"'{os.path.basename(DATA_PATH)}' not found in '{os.path.dirname(DATA_PATH)}' directory.")
    except json.JSONDecodeError:
        logging.error(f"Could not decode '{os.path.basename(DATA_PATH)}'. Make sure it is a valid JSON file.")
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
