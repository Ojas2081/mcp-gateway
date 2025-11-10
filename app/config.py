from pydantic import BaseSettings, AnyUrl

class Settings(BaseSettings):
    APP_NAME: str = 'async-mcp-gateway'
    DATABASE_URL: str = 'sqlite+aiosqlite:///./gateway.db'
    REDIS_URL: AnyUrl | str = 'redis://redis:6379/0'
settings = Settings()
