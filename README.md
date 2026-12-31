🚀 Automated Crypto & Market Price Alert Bot

A lightweight, serverless Python automation bot that tracks real-time cryptocurrency prices using the CoinGecko API and sends instant notifications to Telegram when target price thresholds are crossed.

✨ Key Features

• 24/7 Cloud Execution: Powered by GitHub Actions (runs every 15 minutes at $0 server cost).
• Real-Time Data: Fetches live USD valuations without needing paid API keys.
• Instant Alerts: Delivers formatted Markdown notifications directly to Telegram.

🛠️ Tech Stack

• Language: Python 3.11
• APIs: CoinGecko REST API, Telegram Bot API
• Automation: GitHub Actions (CI/CD Cron Workflows)

⚙️ Setup Instructions

1. Fork or clone this repository.
2. Create a Telegram bot via @BotFather to get your TG_TOKEN and fetch your TG_CHAT_ID.
3. Go to Settings > Secrets and variables > Actions in your repository and add TG_TOKEN and TG_CHAT_ID.
4. Enable workflows under the Actions tab.
