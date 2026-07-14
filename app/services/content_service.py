"""Content generation service"""

import json
from typing import List, Dict, Any
import anthropic
from app.config import get_settings
import logging

logger = logging.getLogger(__name__)
settings = get_settings()


class ContentService:
    """Service for generating original LinkedIn content"""

    def __init__(self):
        """Initialize Anthropic client"""
        self.client = anthropic.Anthropic(api_key=settings.anthropic_api_key)
        self.model = settings.anthropic_model

    def generate_post_idea(
        self,
        analysis: Dict[str, Any],
        company_context: str,
        tone: str = "professional",
        length: str = "medium",
    ) -> Dict[str, Any]:
        """
        Generate an original post idea based on competitor analysis

        Args:
            analysis: Analysis results from competitors
            company_context: Your company's industry/focus
            tone: Tone of the post
            length: Length preference

        Returns:
            Generated post idea with content and metadata
        """
        prompt = f"""
        Based on this competitor analysis, generate an original LinkedIn post for our company.

        COMPETITOR ANALYSIS:
        {json.dumps(analysis, indent=2)}

        OUR COMPANY CONTEXT:
        {company_context}

        POST REQUIREMENTS:
        - Tone: {tone}
        - Length: {length}
        - Make it original, NOT copying competitors
        - Inspire action or engagement
        - Professional yet personable

        Generate a JSON response with:
        1. title: Catchy title/headline
        2. content: Full post content (LinkedIn format, 1-3 paragraphs)
        3. suggested_hashtags: 5-7 relevant hashtags (list)
        4. key_points: 3-5 key messages (list)
        5. call_to_action: Optional CTA to encourage engagement
        6. content_type: Type of content (educational/thought-leadership/achievement/industry-insight/other)
        7. best_posting_time: Recommended time to post (e.g., "Tuesday 9 AM")

        Return only valid JSON.
        """

        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=2048,
                messages=[{"role": "user", "content": prompt}],
            )

            response_text = message.content[0].text
            generated_post = json.loads(response_text)
            return generated_post

        except Exception as e:
            logger.error(f"Error generating post: {e}")
            raise

    def generate_graphics_brief(
        self,
        post_content: str,
        company_context: str,
        design_preferences: Dict[str, Any] = None,
    ) -> Dict[str, Any]:
        """
        Generate graphics specifications for design teams

        Args:
            post_content: The post content
            company_context: Company info for branding
            design_preferences: User's design preferences

        Returns:
            Graphics metadata and design brief
        """
        prompt = f"""
        Create a graphics design brief for this LinkedIn post:

        POST CONTENT:
        {post_content}

        COMPANY CONTEXT:
        {company_context}

        USER PREFERENCES:
        {json.dumps(design_preferences or {}, indent=2)}

        Generate a JSON response with:
        1. color_palette: 3-4 hex color codes (list) that complement the post
        2. style: Design style (modern/minimalist/bold/creative/data-driven)
        3. recommended_format: Image dimensions (e.g., "1200x627")
        4. design_elements: Specific elements to include (list)
        5. typography: Font style recommendations
        6. layout: How to arrange text and visuals
        7. key_visual: What visual element should be primary
        8. design_brief: Detailed brief for designers (text)

        Return only valid JSON.
        """

        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                messages=[{"role": "user", "content": prompt}],
            )

            response_text = message.content[0].text
            graphics_brief = json.loads(response_text)
            return graphics_brief

        except Exception as e:
            logger.error(f"Error generating graphics brief: {e}")
            raise
