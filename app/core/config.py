from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # nomes minúsculos, simples
    db_host: str = "127.0.0.1"
    db_port: int = 3306
    db_user: str = "foodtime"
    db_pass: str = "Foodtime123"  # ajusta aqui se for outra senha
    db_name: str = "foodtime"

    model_config = SettingsConfigDict(
        env_file=".env",      # carrega do .env se existir
        extra="ignore",       # ignora variáveis extras
        case_sensitive=False, # não diferencia maiúsc/minúsc
    )


settings = Settings()
