from redis import Redis
from rq import Queue
from dotenv import load_dotenv
import os

load_dotenv()

REDIS_URL = os.getenv("REDIS_URL")

redis_conn = Redis.from_url(REDIS_URL, ssl_cert_reqs=None)
task_queue = Queue("tasks", connection=redis_conn)