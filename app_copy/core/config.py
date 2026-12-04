from dataclasses import dataclass

DATABASE_URL = "postgresql://postgres:admin@localhost:15433/postgres"

@dataclass(frozen = True)
class Settings():
    DATABASE_URL: str
    

def get_settings():
    return Settings()
    
    


