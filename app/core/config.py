from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Clinical Intelligence Backend"
    app_version: str = "0.1.0"
    api_v1_prefix: str = "/api/v1"
    cip_profile: str = "p0"
    cip_mcp_transport: str = "inproc"
    cip_allowed_origins: str = "http://localhost:5173"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def allowed_origins(self) -> list[str]:
        return [origin.strip() for origin in self.cip_allowed_origins.split(",") if origin.strip()]


settings = Settings()
