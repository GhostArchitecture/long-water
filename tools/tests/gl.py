import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch(); pg=await b.new_page(); print('WebGL here in Safari engine:',await pg.evaluate("(()=>{const c=document.createElement('canvas');return [!!c.getContext('webgl2'),!!document.createElement('canvas').getContext('webgl')]})()")); await b.close()
asyncio.run(main())
