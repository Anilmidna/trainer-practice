  pipeline.py — resolved
## Last reviewed by: asfdasdfasdf (Chennai team)
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def extract():
    print("Pulling orders from Swiggy API...")
 
def transform():
    print("Cleaning and enriching order data...")
 
def load():
    print("Writing to Redshift warehouse...")
 
extract()
transform()
load()
def validate():
    print("Checking for null order IDs...")
    print("Checking delivery time outliers...")
"# branch protection test" 
"# branch protectionasdf test" 
"# hotfix: null check" 
