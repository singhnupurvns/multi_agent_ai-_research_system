from langchain.tools import  tool  
import requests 
from bs4 import BeautifulSoup 
from tavily import TavilyClient 
import os 
from dotenv import load_dotenv 
load_dotenv() 

from rich import print

tavily = TavilyClient(api_key = os.getenv("TAVILY_API_KEY")) 
@tool
def web_search(query: str) -> str: 
    """ Search the web for reccent reliable information on the topic .Returns Titles,URLS and snippets.""" 
    results = tavily.search(query=query,max_results=5) 
    out = [] 
    for r in results['results']:
        out.append(f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n") 
    
    return "\n----\n".join(out) 
print(web_search.invoke("What is the recent news of US and China relations?)")) 

@tool 
def scrape_url(url_str: str) -> str: 
    """Scrape and return clean text content from a given URL for deeper reading.""" 
    try:
        resp = requests.get(url_str ,timeout = 8,headers={"User-Agent": "Mozilla/5.0"}) 
        soup = BeautifulSoup(resp.text,"html.parser") 
        for tag in soup(["script","style","nav","footer"]): 
            tag.decompose() 
        return soup.get_text(seperater=" ",strip= True)[:2000] 
    except Exception as e: 
        return f"Could not scrape the URL: {str(e)}"

        
   
       
    
      
