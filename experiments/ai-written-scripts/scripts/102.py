# packages: scrapy
# task: scrape quotes with a Scrapy spider
import json
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import scrapy
from scrapy.crawler import CrawlerProcess

site = Path("site")
site.mkdir(exist_ok=True)
(site / "index.html").write_text(
    '<div class="quote"><span class="text">Be yourself</span><small>Wilde</small></div>'
    '<a class="next" href="page2.html">next</a>')
(site / "page2.html").write_text(
    '<div class="quote"><span class="text">Stay hungry</span><small>Jobs</small></div>')

handler = partial(SimpleHTTPRequestHandler, directory=str(site))
server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
threading.Thread(target=server.serve_forever, daemon=True).start()


class QuotesSpider(scrapy.Spider):
    name = "quotes"

    async def start(self):
        yield scrapy.Request(f"http://127.0.0.1:{server.server_port}/index.html")

    def parse(self, response):
        for quote in response.css("div.quote"):
            yield {"text": quote.css("span.text::text").get(),
                   "author": quote.xpath(".//small/text()").get()}
        next_page = response.css("a.next::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)


process = CrawlerProcess(settings={"FEEDS": {"quotes.json": {"format": "json", "overwrite": True}},
                                   "LOG_LEVEL": "WARNING", "ROBOTSTXT_OBEY": False})
process.crawl(QuotesSpider)
process.start()
server.shutdown()
print(json.loads(Path("quotes.json").read_text()))
