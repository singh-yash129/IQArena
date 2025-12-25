
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect
from flask_jwt_extended import JWTManager
from flask_mail import Mail
import redis


from flask_caching import Cache
db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()
jwt = JWTManager()
mail = Mail()


redis_client = redis.StrictRedis(
    host="localhost",
    port=6379,
    db=0,


    decode_responses=True
)

cache = Cache(config={'CACHE_TYPE': 'redis', 'CACHE_REDIS_HOST': 'localhost', 'CACHE_REDIS_PORT': 6379, 'CACHE_REDIS_DB': 0, 'CACHE_DEFAULT_TIMEOUT': 300})