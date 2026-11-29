
from django.contrib import admin
from .models import NewsArticle


@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):

    list_display = [
        "title",
        "category",
        "author_name",
        "published_at",
        "is_featured",
        "is_published",
        "ordering",
        "related_projects",
    ]

    list_filter = [
        "category",
        "is_featured",
        "is_published",
        "published_at",
    ]

    search_fields = [
        "title",
        "excerpt",
        "content",
        "author_name",
        "projects__title",
    ]

    prepopulated_fields = {
        "slug": ("title",)
    }

    filter_horizontal = ("projects",)

    ordering = [
        "-published_at",
        "-created_at",
    ]

    @admin.display(description="Related Projects")
    def related_projects(self, obj):
        return ", ".join(
            obj.projects.values_list("title", flat=True)
        )

    fieldsets = (
        (
            "Article Information",
            {
                "fields": (
                    "title",
                    "slug",
                    "category",
                    "excerpt",
                    "content",
                )
            },
        ),
        (
            "Related Projects",
            {
                "fields": (
                    "projects",
                )
            },
        ),
        (
            "Image",
            {
                "fields": (
                    "featured_image",
                    "image_alt_text",
                )
            },
        ),
        (
            "Publishing",
            {
                "fields": (
                    "author_name",
                    "published_at",
                    "is_featured",
                    "is_published",
                    "ordering",
                )
            },
        ),
    )
