"""AI-powered post analysis service"""

import json
from typing import List, Dict, Any
import anthropic
from app.config import get_settings
import logging

logger = logging.getLogger(__name__)
settings = get_settings()


class AnalysisService:
    """Service for analyzing LinkedIn posts with Claude AI"""

    def __init__(self):
        """Initialize Anthropic client"""
        self.client = anthropic.Anthropic(api_key=settings.anthropic_api_key)
        self.model = settings.anthropic_model

    def analyze_post(
        self, content: str, engagement_metrics: Dict[str, int]
    ) -> Dict[str, Any]:
        """
        Analyze a LinkedIn post for themes, sentiment, and insights

        Args:
            content: Post content text
            engagement_metrics: Likes, comments, shares

        Returns:
            Analysis results with themes, sentiment, insights
        """
        prompt = f"""
        Analyze this LinkedIn post and provide insights:

        POST CONTENT:
        {content}

        ENGAGEMENT METRICS:
        - Likes: {engagement_metrics.get('likes', 0)}
        - Comments: {engagement_metrics.get('comments', 0)}
        - Shares: {engagement_metrics.get('shares', 0)}

        Please provide a JSON response with:
        1. themes: List of main themes/topics (list of strings)
        2. sentiment: Overall sentiment (positive/neutral/negative)
        3. key_insights: Key takeaways from this post (list of strings)
        4. engagement_score: Score from 0-100 based on metrics
        5. trending_elements: What makes this post engaging (list of strings)
        6. content_type: Type of content (educational/promotional/thought-leadership/personal/other)
        7. call_to_action: If present, what's the CTA? (string or null)

        Return only valid JSON.
        """

        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                messages=[{"role": "user", "content": prompt}],
            )

            response_text = message.content[0].text
            # Parse JSON from response
            analysis = json.loads(response_text)
            return analysis

        except Exception as e:
            logger.error(f"Error analyzing post: {e}")
            raise

    def analyze_multiple_posts(self, posts: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Analyze multiple posts and identify patterns

        Args:
            posts: List of posts with content and metrics

        Returns:
            Aggregated analysis and trends
        """
        posts_text = "\n\n".join(
            [
                f"Post {i+1}:\n{post.get('content', '')}\n"
                f"Engagement: {post.get('engagement_metrics', {})}"
                for i, post in enumerate(posts)
            ]
        )

        prompt = f"""
        Analyze these LinkedIn posts from competitors and identify patterns:

        {posts_text}

        Provide a JSON response with:
        1. common_themes: Most frequent themes across posts (list)
        2. trending_topics: Topics gaining traction (list)
        3. content_strategy: Observed content strategy patterns (list)
        4. engagement_patterns: What drives engagement (list)
        5. recommended_approach: Recommendations for our company (list)
        6. opportunities: Content opportunities identified (list)

        Return only valid JSON.
        """

        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=2048,
                messages=[{"role": "user", "content": prompt}],
            )

            response_text = message.content[0].text
            analysis = json.loads(response_text)
            return analysis

        except Exception as e:
            logger.error(f"Error analyzing multiple posts: {e}")
            raise
