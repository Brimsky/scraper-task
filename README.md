# Hacker News Scraper Dashboard

A full-stack application that scrapes Hacker News articles and provides a web dashboard to view, search, and manage them.

## Quick Start

### 1. Clone and Setup

```bash
git clone <repository-url>
cd scraper-task
```

### 2. Backend Setup

```bash
cd backend

# Copy environment file
cp .env.example .env

# Start services with Laravel Sail
./vendor/bin/sail up -d

# Run database migrations
./vendor/bin/sail artisan migrate -seed
```

### 3. Frontend Setup

```bash
cd frontend

bun install

bun dev
```

### 4. Environment Configuration

**Backend (.env):**
```env
APP_NAME=Laravel
APP_ENV=local
APP_KEY=base64:DjJ0Rn4G2mXMHfKc3vJMkHlo124bH0WHCXXg/AV5t44=
APP_DEBUG=true
APP_URL=http://localhost

APP_LOCALE=en
APP_FALLBACK_LOCALE=en
APP_FAKER_LOCALE=en_US

APP_MAINTENANCE_DRIVER=file
# APP_MAINTENANCE_STORE=database

PHP_CLI_SERVER_WORKERS=4

BCRYPT_ROUNDS=12

LOG_CHANNEL=stack
LOG_STACK=single
LOG_DEPRECATIONS_CHANNEL=null
LOG_LEVEL=debug

DB_CONNECTION=pgsql
DB_HOST=pgsql
DB_PORT=5432
DB_DATABASE=api
DB_USERNAME=sail
DB_PASSWORD=password

SESSION_DRIVER=database
SESSION_LIFETIME=120
SESSION_ENCRYPT=false
SESSION_PATH=/
SESSION_DOMAIN=null

BROADCAST_CONNECTION=log
FILESYSTEM_DISK=local
QUEUE_CONNECTION=database

CACHE_STORE=database
# CACHE_PREFIX=

MEMCACHED_HOST=127.0.0.1

REDIS_CLIENT=phpredis
REDIS_HOST=127.0.0.1
REDIS_PASSWORD=null
REDIS_PORT=6379

MAIL_MAILER=log
MAIL_SCHEME=null
MAIL_HOST=127.0.0.1
MAIL_PORT=2525
MAIL_USERNAME=null
MAIL_PASSWORD=null
MAIL_FROM_ADDRESS="hello@example.com"
MAIL_FROM_NAME="${APP_NAME}"

AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_DEFAULT_REGION=us-east-1
AWS_BUCKET=
AWS_USE_PATH_STYLE_ENDPOINT=false

VITE_APP_NAME="${APP_NAME}"
```

**Frontend (.env):**
```env
VITE_API_URL=http://localhost/api
```

## Usage

### Running the Scraper

To scrape Hacker News articles:

```bash
cd backend
./vendor/bin/sail artisan scrape:hackernews
```
or if dosen't work then try
```bash
cd backend
php artisan scrape:hackernews
```

### Accessing the Dashboard

1. Open your browser to `http://localhost:5173`
2. Login with your credentials
3. Browse, search, and manage articles