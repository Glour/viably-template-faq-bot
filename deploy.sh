#!/bin/bash
set -e

echo "🚀 Deploying FAQ Bot..."

if [ ! -f .env ]; then
    echo "❌ .env file not found!"
    exit 1
fi

echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

echo "🔧 Creating systemd service..."
sudo tee /etc/systemd/system/faq-bot.service > /dev/null <<EOF
[Unit]
Description=Telegram FAQ Bot
After=network.target

[Service]
Type=simple
User=$USER
WorkingDirectory=$(pwd)
ExecStart=$(which python3) $(pwd)/bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable faq-bot
sudo systemctl restart faq-bot

echo "✅ FAQ Bot deployed!"
echo "📊 Status: sudo systemctl status faq-bot"
echo "📜 Logs: sudo journalctl -u faq-bot -f"
