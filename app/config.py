class Config:
    SECRET_KEY = "dev-secret"
    JWT_SECRET_KEY = "jwt-secret"
    SQLALCHEMY_DATABASE_URI = "sqlite:///tasks.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
