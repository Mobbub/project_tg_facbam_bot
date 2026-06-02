from sqlalchemy import Column, Integer, String, DECIMAL, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = 'users_facbam_bot'
    
    chat_id = Column(Integer, primary_key=True)
    username = Column(String(255))
    first_name = Column(String(255))
    last_name = Column(String(255))
    phone_number = Column(String(50))
    player_id = Column(String(255), default='e5e8e2a6-d716-4493-b949-e16965f41654')
    faceit_profile = Column(String(255))

class Player(Base):
    __tablename__ = 'players'
    
    player_id = Column(String(255), primary_key=True)
    nickname = Column(String(255))
    rank_facbam = Column(String(255))
    change_rank = Column(Integer, default=1)
    last_match = Column(String(255))
    rating = Column(DECIMAL(5, 2), default=0)
    count_rating = Column(Integer, default=0)
    cout_comments = Column(Integer, default=0)
    avatar = Column(String(255))
    elo = Column(Integer)
    avg_kills = Column(Integer)
    avg_deaths = Column(Integer)
    avg_assists = Column(Integer)
    kd = Column(DECIMAL(5, 2))
    kr = Column(DECIMAL(5, 2))
    adr = Column(DECIMAL(5, 2))
    hs = Column(Integer)
    elo_max = Column(Integer)
    total_matches = Column(Integer)
    
class Comment(Base):
    __tablename__ = 'comments'
    
    id_comment = Column(Integer, primary_key=True, autoincrement=True)
    text_comment = Column(String(501))
    player_id = Column(String(255))
    chat_id = Column(Integer)
    
class Evaluate(Base):
    __tablename__ = 'evaluate'
    
    id_evaluate = Column(Integer, primary_key=True, autoincrement=True)
    evaluate = Column(Integer, default=0)
    player_id = Column(String(255))
    chat_id = Column(Integer)
    
class AnalyticsEvent(Base):
    __tablename__ = "analytics_events"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    chat_id = Column(Integer)
    username = Column(String(255))

    event_type = Column(String(50))
    # message / button

    event_name = Column(String(255))
    # next / comments / evaluate

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )