
from django.db import models
from django.utils.text import slugify


class NewsArticle(models.Model):

    CATEGORY_CHOICES = [
        ("news", "News"),
        ("field_story", "Field Story / Impact Story"),
        ("event_report", "Event Report"),
        ("analysis", "Thematic Analysis"),
        ("announcement", "Announcement"),
        ("staff_voice", "Staff Voice"),
    ]

    title = models.CharField(max_length=250)

    slug = models.SlugField(
        max_length=255,
        unique=True,
        blank=True,
    )

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default="news",
    )

    excerpt = models.TextField(
        help_text="Short summary shown on news listing cards.",
    )

    content = models.TextField()

    featured_image = models.ImageField(
        upload_to="news/",
        blank=True,
        null=True,
    )

    image_alt_text = models.CharField(
        max_length=250,
        blank=True,
        help_text="Accessible description of the featured image.",
    )

    video_url = models.URLField(
        blank=True,
        help_text="Optional video URL related to this story.",
    )

    projects = models.ManyToManyField(
        "projects.Project",
        blank=True,
        related_name="news_articles",
        help_text="Select the projects related to this article or story.",
    )

    author_name = models.CharField(
        max_length=150,
        blank=True,
    )

    published_at = models.DateTimeField(
        blank=True,
        null=True,
    )

    is_featured = models.BooleanField(
        default=False,
    )

    is_published = models.BooleanField(
        default=False,
    )

    ordering = models.PositiveIntegerField(
        default=0,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = [
            "-is_featured",
            "-published_at",
            "ordering",
            "-created_at",
        ]
        verbose_name = "News Article"
        verbose_name_plural = "News Articles"

    def save(self, *args, **kwargs):

        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


# =====================================================
# NEWS ARTICLE GALLERY IMAGES
# =====================================================

class NewsArticleImage(models.Model):

    article = models.ForeignKey(
        NewsArticle,
        on_delete=models.CASCADE,
        related_name="gallery_images",
    )

    image = models.ImageField(
        upload_to="news/gallery/",
    )

    alt_text = models.CharField(
        max_length=250,
        blank=True,
        help_text="Accessible description of this image.",
    )

    caption = models.CharField(
        max_length=300,
        blank=True,
        help_text="Optional caption displayed below the image.",
    )

    ordering = models.PositiveIntegerField(
        default=0,
        help_text="Lower numbers appear first.",
    )

    is_active = models.BooleanField(
        default=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["ordering", "id"]
        verbose_name = "News Gallery Image"
        verbose_name_plural = "News Gallery Images"

    def __str__(self):
        return f"{self.article.title} - Gallery Image"
