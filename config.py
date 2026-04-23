class Config:
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:root@localhost/user_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = 'super-secret-key'
