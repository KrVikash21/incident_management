#!/bin/bash
set -e

zip -r archive.zip frontend incident_management_system \
  -x "**/__pycache__/*" "**/*.pyc" "**/node_modules/*" "**/.venv/*"
echo "Created archive.zip containing frontend and incident_management_system"