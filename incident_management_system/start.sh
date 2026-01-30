#!/usr/bin/env bash
set -e


RESET_DB=false
RESET_ENV=false

for arg in "$@"; do
  case $arg in
    -db) RESET_DB=true ;;
    -env) RESET_ENV=true ;;
  esac
done

PROJECT="incident_management_system"
VENV="../venv"
REQ="requirements.txt"
MANAGE="manage.py"

echo "Bootstrapping $PROJECT"


if [ ! -d "$VENV" ]; then
  if [ "$RESET_ENV" = true ]; then
    echo "Creating virtualenv..."
    python3 -m venv $VENV
  else
    echo "Virtualenv not found"
    echo "Re-run with: ./start.sh -env"
    exit 1
  fi
else
  echo "Virtualenv exists"
fi

echo "Activating virtualenv..."
source $VENV/bin/activate


if [ "$RESET_ENV" = true ]; then
  echo "Installing dependencies..."
  pip install --upgrade pip
  pip install -r $REQ
else
  echo "Using existing dependencies"
fi

if [ ! -f ".env" ]; then
  echo ".env file missing"
  exit 1
fi

export $(grep -v '^#' .env | xargs)


# echo "Checking PostgreSQL connection..."

# if ! command -v psql >/dev/null 2>&1; then
#   echo "PostgreSQL not installed"
#   echo "Install PostgreSQL and re-run"
#   exit 1
# fi

# if ! psql -h "$DATABASE_HOST" -U "$DATABASE_USER" -d postgres -c '\q' 2>/dev/null; then
#   echo "Cannot connect to PostgreSQL"
#   echo "Install PostgreSQL and re-run"
#   exit 1
# fi

# echo "PostgreSQL reachable"

# DB_EXISTS=$(psql postgres -tAc "SELECT 1 FROM pg_database WHERE datname='$DATABASE_NAME'")
# USER_EXISTS=$(psql postgres -tAc "SELECT 1 FROM pg_roles WHERE rolname='$DATABASE_USER'")

# if [[ -z "$DB_EXISTS" || -z "$USER_EXISTS" ]]; then
#   echo "Database or user missing"

#   if [ "$RESET_DB" = false ]; then
#     echo "Re-run with -db to create database and user"
#     exit 1
#   fi

#   echo "Creating database and user..."

#   psql postgres <<EOF
# DO \$\$
# BEGIN
#   IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = '$DATABASE_USER') THEN
#     CREATE USER $DATABASE_USER WITH PASSWORD '$DATABASE_PASSWORD';
#   END IF;

#   IF NOT EXISTS (SELECT FROM pg_database WHERE datname = '$DATABASE_NAME') THEN
#     CREATE DATABASE $DATABASE_NAME OWNER $DATABASE_USER;
#   END IF;

#   GRANT ALL PRIVILEGES ON DATABASE $DATABASE_NAME TO $DATABASE_USER;
# END
# \$\$;
# EOF
# fi

if [ "$RESET_DB" = true ]; then
  echo "Removing migrations (fresh DB)"
  find . -path "*/migrations/*.py" ! -name "__init__.py" -delete
  find . -path "*/migrations/*.pyc" -delete
else
  echo "Keeping existing migrations"
fi


echo "Running Django migrations..."
python $MANAGE makemigrations
python $MANAGE migrate


echo "Server running at http://0.0.0.0:8000"
python $MANAGE runserver 0.0.0.0:8000
