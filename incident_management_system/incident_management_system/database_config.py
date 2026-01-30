from incident_management_system.settings import BASE_DIR, env



# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.sqlite3',
#         'NAME': BASE_DIR / 'db.sqlite3',
#     }
# }

#Postgresql Config
DATABASES = {
        "default": {
            "ENGINE": env("DATABASE_ENGINE"),
            "NAME": env("DATABASE_NAME"),
            "USER": env("DATABASE_USER"),
            "PASSWORD": env("DATABASE_PASSWORD"),
            "HOST": env("DATABASE_HOST"),
            "PORT": env("DATABASE_PORT"),
        },

    }


#create db config:
'''
CREATE DATABASE incident_db;
CREATE USER incident_user WITH PASSWORD 'incident_pass';
ALTER ROLE incident_user SET client_encoding TO 'utf8';
ALTER ROLE incident_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE incident_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE incident_db TO incident_user;
'''


CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": env("REDIS_URL"),
    }
}

SESSION_ENGINE = "django.contrib.sessions.backends.cache"
SESSION_CACHE_ALIAS = "default"

from pymongo import MongoClient

MONGO_CLIENT = MongoClient(env("MONGO_URL"))
MONGO_DB = MONGO_CLIENT["incident_logs"]

CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_redis.core.RedisChannelLayer",
        "CONFIG": {
            "hosts": [env("REDIS_URL")],
        },
    },
}



MINIO_ENDPOINT = env("MINIO_ENDPOINT", default="localhost:9000")
MINIO_ACCESS_KEY = env("MINIO_ACCESS_KEY", default="minioadmin")
MINIO_SECRET_KEY = env("MINIO_SECRET_KEY", default="minioadmin")
MINIO_BUCKET = env("MINIO_BUCKET", default="incident-reports")
MINIO_USE_SSL = env.bool("MINIO_USE_SSL", default=False)

