# from pydantic_settings import BaseSettings

# class Settings(BaseSettings):
#   database_hostname: str="postgresql"
#   databse_password:str
#   database_port:int
#   database_username:str
#   database_name:str="postgres"
#   secret_key:str
#   algorithm:str
#   access_token_expire_minutes:int

#   class Config:
#     env_file=".env"



# settings=Settings()
# # print("cuurent path is ",settings.path)
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_hostname: str
    database_password: str
    database_port: int
    database_username: str
    database_name: str 
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()