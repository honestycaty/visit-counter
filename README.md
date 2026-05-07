# Visit Counter API 🐳

A multi-container app using Flask + Redis. Counts visits and stores them in Redis.

## Architecture

```
Your request → Flask container (port 5002)
                      ↓
               Redis container (port 6379)
               stores the count
```

## Run with Docker

```bash
docker-compose up -d
```

This starts TWO containers:
- `visit-api` — Flask app
- `visit-redis` — Redis database

## Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API info |
| `/visit` | GET | Record a visit + get count |
| `/count` | GET | Get current count |
| `/reset` | POST | Reset counter to 0 |

## Test it

```bash
# Record visits
curl http://localhost:5002/visit
curl http://localhost:5002/visit
curl http://localhost:5002/visit

# Check count
curl http://localhost:5002/count

# Reset
curl -X POST http://localhost:5002/reset
```
