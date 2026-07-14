"""Database configuration and models"""

from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
from app.config import get_settings

settings = get_settings()

# Create engine
engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False} if "sqlite" in settings.database_url else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


class Competitor(Base):
    """Competitor model"""
    __tablename__ = "competitors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    linkedin_url = Column(String, unique=True)
    linkedin_company_id = Column(String, nullable=True)
    industry = Column(String, nullable=True)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_synced = Column(DateTime, nullable=True)
    
    # Relationships
    posts = relationship("LinkedInPost", back_populates="competitor", cascade="all, delete-orphan")


class LinkedInPost(Base):
    """LinkedIn post model"""
    __tablename__ = "linkedin_posts"

    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(String, unique=True, index=True)
    competitor_id = Column(Integer, ForeignKey("competitors.id"))
    author = Column(String)
    content = Column(Text)
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    engagement_rate = Column(Float, default=0.0)
    posted_at = Column(DateTime)
    fetched_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    competitor = relationship("Competitor", back_populates="posts")
    analyses = relationship("PostAnalysis", back_populates="post", cascade="all, delete-orphan")


class PostAnalysis(Base):
    """Post analysis results"""
    __tablename__ = "post_analyses"

    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("linkedin_posts.id"))
    themes = Column(Text)  # JSON stored as text
    sentiment = Column(String)
    key_insights = Column(Text)  # JSON stored as text
    engagement_score = Column(Float)
    trending_elements = Column(Text)  # JSON stored as text
    content_type = Column(String)
    call_to_action = Column(String, nullable=True)
    analyzed_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    post = relationship("LinkedInPost", back_populates="analyses")


class GeneratedContent(Base):
    """Generated post ideas"""
    __tablename__ = "generated_content"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    content = Column(Text)
    suggested_hashtags = Column(Text)  # JSON stored as text
    key_points = Column(Text)  # JSON stored as text
    tone = Column(String)
    inspired_by_competitors = Column(Text)  # JSON stored as text (list of competitor IDs)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Graphics metadata
    color_palette = Column(Text, nullable=True)  # JSON
    design_style = Column(String, nullable=True)
    design_brief = Column(Text, nullable=True)
    recommended_format = Column(String, nullable=True)
    design_elements = Column(Text, nullable=True)  # JSON


# Create tables
Base.metadata.create_all(bind=engine)


def get_db():
    """Dependency for getting database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
