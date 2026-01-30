#!/bin/bash
set -e

echo "Setting up Frontend (Vite + React 19)"

if ! command -v node >/dev/null 2>&1; then
  echo "Node.js not found."
  echo "Install Node.js >= 18 (recommended 20 LTS)"
  exit 1
fi

NODE_VERSION=$(node -v)
echo "Node version: $NODE_VERSION"


if ! command -v npm >/dev/null 2>&1; then
  echo "npm not found."
  exit 1
fi

echo "Cleaning old installs..."
rm -rf node_modules package-lock.json

echo "Installing dependencies..."
npm install

echo "Verifying critical packages..."
npm list react react-dom react-router-dom axios vite >/dev/null

echo "Frontend setup completed successfully!"
echo ""
echo "Start dev server:"
npm run dev
