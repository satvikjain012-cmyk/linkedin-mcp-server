"""Pydantic models for request/response validation"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# Competitor Models
class CompetitorCreate(BaseModel):
    """Create competitor request"""

    name: str = Field(..., description="Competitor company name")
    linkedin_url: str = Field(..., description="LinkedIn company profile URL")
    industry: Optional[str] = Field(None, description="Industry classification")
    description: Optional[str] = Field(None, description="Brief description")


class CompetitorResponse(CompetitorCreate):
    """Competitor response model"""

    id: int
    created_at: datetime
    last_synced: Optional[datetime]

    class Config:
        from_attributes = True


# Post Models
class LinkedInPost(BaseModel):
    """LinkedIn post model"""

    post_id: str = Field(..., description="LinkedIn post ID")
    competitor_id: int
    author: str
    content: str
    likes: int = 0
    comments: int = 0
    shares: int = 0
    engagement_rate: float = 0.0
    posted_at: datetime
    fetched_at: datetime


class PostAnalysis(BaseModel):
    """Post analysis result"""

    post_id: str
    themes: List[str] = Field(..., description="Identified themes")
    sentiment: str = Field(..., description="positive/neutral/negative")
    key_insights: List[str]
    engagement_score: float
    trending_elements: List[str]


# Content Generation Models
class PostGenerationRequest(BaseModel):
    """Generate post idea request"""

    competitor_ids: List[int] = Field(..., description="IDs of competitors to analyze")
    topics: Optional[List[str]] = Field(None, description="Specific topics to focus on")
    tone: str = Field(default="professional", description="professional/casual/inspirational")
    company_context: str = Field(..., description="Your company's industry/focus")
    length: str = Field(default="medium", description="short/medium/long")


class GeneratedPost(BaseModel):
    """Generated post idea"""

    id: Optional[str] = None
    title: str
    content: str
    suggested_hashtags: List[str]
    key_points: List[str]
    tone_used: str
    inspired_by_competitors: List[int]
    created_at: Optional[datetime] = None


class GraphicsMetadata(BaseModel):
    """Graphics specifications for design tools"""

    color_palette: List[str]
    style: str = Field(..., description="modern/minimalist/bold/creative")
    include_stats: bool = False
    stats_data: Optional[dict] = None
    recommended_format: str = Field(default="1200x627", description="LinkedIn image size")
    design_elements: List[str] = []


class PostWithGraphicsBrief(BaseModel):
    """Generated post with graphics brief"""

    post: GeneratedPost
    graphics: GraphicsMetadata
    design_brief: str


# Trend Models
class TrendingTopic(BaseModel):
    """Trending topic from competitor analysis"""

    topic: str
    frequency: int
    sentiment: str
    posts_count: int
    average_engagement: float
