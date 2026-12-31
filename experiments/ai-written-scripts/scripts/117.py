# packages: locust
# task: load test a local web server
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from locust import HttpUser, between, task
from locust.env import Environment
import gevent


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Length", "2")
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *args):
        pass


server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()


class WebUser(HttpUser):
    host = f"http://127.0.0.1:{server.server_port}"
    wait_time = between(0.05, 0.2)

    @task(3)
    def index(self):
        self.client.get("/")

    @task(1)
    def item(self):
        self.client.get("/item/1", name="/item/[id]")


env = Environment(user_classes=[WebUser])
runner = env.create_local_runner()
runner.start(10, spawn_rate=10)
gevent.spawn_later(5, runner.quit)
runner.greenlet.join()
server.shutdown()

total = env.stats.total
print("requests:", total.num_requests, "failures:", total.num_failures)
print("avg ms:", total.avg_response_time, "p95:", total.get_response_time_percentile(0.95))
