from flask import Flask
import redis

app = Flask(__name__)

# Connect to Redis container
redis_client = redis.Redis(
    host='redis',
    port=6379,
    decode_responses=True
)

@app.route('/')
def home():

    count = redis_client.incr('hits')

    return f"""
    <h1>Docker Compose Demo</h1>
    <h2>Visitor Count: {count}</h2>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
