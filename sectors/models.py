
from django.db import models
from django.core.exceptions import ValidationError
from django.urls import reverse
from django.utils.text import slugify


# =========================================================
# VALIDATION HELPERS
# =========================================================

def validate_word_limit(value, limit):
    if value:
        word_count = len(value.split())

        if word_count > limit:
            raise ValidationError(
                f"This field cannot contain more than {limit} words. "
                f"Current word count: {word_count}."
            )


def validate_12_words(value):
    validate_word_limit(value, 12)


def validate_short_statement(value):
    validate_word_limit(value, 25)


def validate_aim_title(value):
    validate_word_limit(value, 6)


def validate_aim_text(value):
    validate_word_limit(value, 25)


def validate_intervention_title(value):
    validate_word_limit(value, 6)


def validate_intervention_line(value):
    validate_word_limit(value, 15)


def validate_30_words(value):
    validate_word_limit(value, 30)


# =========================================================
# CHOICES
# =========================================================

SECTOR_CHOICES = [
    ("emergency-response-and-protection", "Emergency Response and Protection"),
    ("water-sanitation-and-hygiene", "Water, Sanitation and Hygiene (WASH)"),
    ("food-security-and-livelihoods", "Food Security and Livelihoods"),
    ("health-and-nutrition", "Health and Nutrition"),
    ("education-and-skills-development", "Education and Skills Development"),
    ("economic-empowerment-and-inclusive-growth", "Economic Empowerment and Inclusive Growth"),
    ("good-governance", "Good Governance"),
    ("climate-and-disaster-resilience", "Climate and Disaster Resilience"),
]


PRIORITY_CHOICES = [
    ("respond-to-crises", "Protect and Stabilize"),
    ("build-self-reliance-resilience", "Recover and Build Resilience"),
    ("create-systems-enabling-conditions", "Strengthen Systems and Expand Opportunity"),
]


SECTOR_STATUS_CHOICES = [
    ("planned", "Planned"),
    ("active", "Ongoing"),
    ("completed", "Completed"),
    ("archived", "Archived"),
]


DELIVERY_APPROACH_CHOICES = [
    ("direct-implementation", "Direct Implementation"),
    ("advisory-expertise", "Advisory Expertise"),
    ("advocacy", "Advocacy"),
]


NEWS_CONTENT_TYPE_CHOICES = [
    ("news", "News and Updates"),
    ("impact_story", "Impact Story"),
]


# =========================================================
# 1. MAIN SECTOR PAGE
# =========================================================

class SectorPage(models.Model):

    # Basic Information
    sector_name = models.CharField(
        max_length=100,
        choices=SECTOR_CHOICES,
        unique=True,
    )

    slug = models.SlugField(
        max_length=255,
        unique=True,
        blank=True,
    )

    subtitle = models.CharField(
        max_length=150,
        blank=True,
        validators=[validate_12_words],
        help_text="Optional subtitle. Maximum 12 words.",
    )

    short_statement = models.TextField(
        validators=[validate_short_statement],
        help_text="Maximum 25 words.",
    )

    icon = models.CharField(
        max_length=100,
        blank=True,
        help_text="Optional icon name.",
    )

    # Hero Image
    hero_image = models.ImageField(
        upload_to="sectors/hero/",
        blank=True,
        null=True,
    )

    hero_image_alt = models.CharField(
        max_length=250,
        blank=True,
    )

    hero_image_caption = models.CharField(
        max_length=250,
        blank=True,
    )

    hero_image_credit = models.CharField(
        max_length=250,
        blank=True,
    )

    # Hero Details
    status = models.CharField(
        max_length=20,
        choices=SECTOR_STATUS_CHOICES,
        default="active",
    )

    duration = models.CharField(
        max_length=150,
        blank=True,
        help_text="Example: January 2024 – December 2025.",
    )

    client = models.CharField(
        max_length=200,
        blank=True,
    )

    donor = models.CharField(
        max_length=200,
        blank=True,
    )

    # Classification
    priorities = models.ManyToManyField(
        "SectorPriority",
        through="SectorPagePriority",
        related_name="sector_pages",
        blank=True,
    )

    delivery_approaches = models.ManyToManyField(
        "SectorDeliveryApproach",
        through="SectorPageDeliveryApproach",
        related_name="sector_pages",
        blank=True,
    )

    sdgs = models.ManyToManyField(
        "SectorSDG",
        through="SectorPageSDG",
        related_name="sector_pages",
        blank=True,
    )

    locations = models.ManyToManyField(
        "SectorLocation",
        through="SectorPageLocation",
        related_name="sector_pages",
        blank=True,
    )

    # Why It Matters
    why_it_matters = models.TextField(
        blank=True,
        help_text="Explain the key challenges and why this sector matters.",
    )

    # How We Deliver
    direct_implementation = models.TextField(blank=True)

    advisory_expertise = models.TextField(blank=True)

    advocacy = models.TextField(blank=True)

    # Project Display Settings
    use_manual_featured_projects = models.BooleanField(
        default=False,
        help_text="Enable to manually select featured projects.",
    )

    # Support Section
    show_support_box = models.BooleanField(default=True)

    support_text = models.TextField(
        blank=True,
        help_text="Sector-specific support message.",
    )

    # Related Sectors
    related_sectors = models.ManyToManyField(
        "self",
        through="SectorRelatedPage",
        symmetrical=False,
        related_name="related_to_sectors",
        blank=True,
    )

    # Publishing
    ordering = models.PositiveIntegerField(default=0)

    is_published = models.BooleanField(default=False)

    last_reviewed = models.DateField(
        blank=True,
        null=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["ordering", "sector_name"]
        verbose_name = "Sector Page"
        verbose_name_plural = "Sector Pages"

    def __str__(self):
        return self.get_sector_name_display()

    def save(self, *args, **kwargs):

        if not self.slug:
            self.slug = slugify(self.sector_name)

        if self.pk:
            old_instance = SectorPage.objects.filter(pk=self.pk).first()

            if (
                old_instance
                and old_instance.is_published
                and old_instance.slug != self.slug
            ):
                raise ValidationError(
                    "The slug of a published sector page cannot be changed."
                )

        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse(
            "sectors:sector_detail",
            kwargs={"slug": self.slug},
        )


# =========================================================
# 2. SECTOR PRIORITIES
# =========================================================

class SectorPriority(models.Model):

    name = models.CharField(
        max_length=100,
        choices=PRIORITY_CHOICES,
        unique=True,
    )

    accent_color = models.CharField(
        max_length=30,
        default="#084843",
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

    def __str__(self):
        return self.get_name_display()


class SectorPagePriority(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="priority_selections",
    )

    priority = models.ForeignKey(
        SectorPriority,
        on_delete=models.CASCADE,
        related_name="sector_selections",
    )

    ordering = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

        constraints = [
            models.UniqueConstraint(
                fields=["sector", "priority"],
                name="unique_sector_priority",
            )
        ]

    def __str__(self):
        return f"{self.sector} - {self.priority}"


# =========================================================
# 3. DELIVERY APPROACHES
# =========================================================

class SectorDeliveryApproach(models.Model):

    name = models.CharField(
        max_length=100,
        choices=DELIVERY_APPROACH_CHOICES,
        unique=True,
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

    def __str__(self):
        return self.get_name_display()


class SectorPageDeliveryApproach(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="delivery_approach_selections",
    )

    delivery_approach = models.ForeignKey(
        SectorDeliveryApproach,
        on_delete=models.CASCADE,
        related_name="sector_selections",
    )

    ordering = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

        constraints = [
            models.UniqueConstraint(
                fields=["sector", "delivery_approach"],
                name="unique_sector_delivery_approach",
            )
        ]

    def __str__(self):
        return f"{self.sector} - {self.delivery_approach}"


# =========================================================
# 4. SUSTAINABLE DEVELOPMENT GOALS (SDGs)
# =========================================================

class SectorSDG(models.Model):

    number = models.PositiveSmallIntegerField(unique=True)

    title = models.CharField(max_length=200)

    icon_image = models.ImageField(
        upload_to="sectors/sdgs/",
        blank=True,
        null=True,
    )

    icon_name = models.CharField(
        max_length=100,
        blank=True,
    )

    class Meta:
        ordering = ["number"]

    def __str__(self):
        return f"SDG {self.number}: {self.title}"


class SectorPageSDG(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="sdg_selections",
    )

    sdg = models.ForeignKey(
        SectorSDG,
        on_delete=models.CASCADE,
        related_name="sector_selections",
    )

    ordering = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

        constraints = [
            models.UniqueConstraint(
                fields=["sector", "sdg"],
                name="unique_sector_sdg",
            )
        ]

    def __str__(self):
        return f"{self.sector} - {self.sdg}"


# =========================================================
# 5. HEADLINE STATISTICS
# =========================================================

class SectorHeadlineStatistic(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="headline_statistics",
    )

    number = models.CharField(max_length=50)

    label = models.CharField(max_length=200)

    source = models.CharField(
        max_length=250,
        blank=True,
    )

    year = models.CharField(
        max_length=20,
        blank=True,
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

    def __str__(self):
        return f"{self.number} - {self.label}"


# =========================================================
# 6. SECTOR AIMS
# =========================================================

class SectorAim(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="aims",
    )

    title = models.CharField(
        max_length=150,
        validators=[validate_aim_title],
        help_text="Maximum 6 words.",
    )

    text = models.TextField(
        validators=[validate_aim_text],
        help_text="Maximum 25 words.",
    )

    priority = models.ForeignKey(
        SectorPriority,
        on_delete=models.PROTECT,
        related_name="sector_aims",
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

    def __str__(self):
        return self.title


# =========================================================
# 7. KEY INTERVENTIONS
# =========================================================

class SectorIntervention(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="interventions",
    )

    icon = models.CharField(
        max_length=100,
        blank=True,
    )

    title = models.CharField(
        max_length=150,
        validators=[validate_intervention_title],
        help_text="Maximum 6 words.",
    )

    line = models.TextField(
        validators=[validate_intervention_line],
        help_text="Maximum 15 words.",
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

    def __str__(self):
        return self.title


# =========================================================
# 8. BENEFICIARY GROUPS
# =========================================================

class SectorBeneficiaryGroup(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="beneficiary_groups",
    )

    title = models.CharField(max_length=200)

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

    def __str__(self):
        return self.title


# =========================================================
# 9. LOCATIONS
# =========================================================

class SectorLocation(models.Model):

    name = models.CharField(
        max_length=150,
        unique=True,
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class SectorPageLocation(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="location_selections",
    )

    location = models.ForeignKey(
        SectorLocation,
        on_delete=models.CASCADE,
        related_name="sector_selections",
    )

    ordering = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

        constraints = [
            models.UniqueConstraint(
                fields=["sector", "location"],
                name="unique_sector_location",
            )
        ]

    def __str__(self):
        return f"{self.sector} - {self.location}"


# =========================================================
# 10. IMPACT STATISTICS
# =========================================================

class SectorImpactStatistic(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="impact_statistics",
    )

    number = models.CharField(max_length=50)

    label = models.CharField(max_length=200)

    period = models.CharField(
        max_length=100,
        blank=True,
    )

    source = models.CharField(
        max_length=250,
        blank=True,
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

    def __str__(self):
        return f"{self.number} - {self.label}"


# =========================================================
# 11. SECTOR PARTNERS
# =========================================================

class SectorPartner(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="partners",
    )

    name = models.CharField(max_length=200)

    logo = models.ImageField(
        upload_to="sectors/partners/",
    )

    website = models.URLField(blank=True)

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

    def __str__(self):
        return self.name


# =========================================================
# 12. FEATURED PROJECT LINKS
# =========================================================

class SectorProjectLink(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="project_links",
    )

    project = models.ForeignKey(
        "projects.Project",
        on_delete=models.CASCADE,
        related_name="sector_page_links",
    )

    is_featured = models.BooleanField(default=False)

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

        constraints = [
            models.UniqueConstraint(
                fields=["sector", "project"],
                name="unique_sector_project",
            )
        ]

    def __str__(self):
        return f"{self.sector} - {self.project}"


# =========================================================
# 13. PUBLICATION LINKS
# =========================================================

class SectorPublicationLink(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="publication_links",
    )

    publication = models.ForeignKey(
        "resources.Publication",
        on_delete=models.CASCADE,
        related_name="sector_page_links",
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

        constraints = [
            models.UniqueConstraint(
                fields=["sector", "publication"],
                name="unique_sector_publication",
            )
        ]

    def __str__(self):
        return f"{self.sector} - {self.publication}"


# =========================================================
# 14. NEWS AND IMPACT STORY LINKS
# =========================================================

class SectorNewsLink(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="news_links",
    )

    article = models.ForeignKey(
        "news.NewsArticle",
        on_delete=models.CASCADE,
        related_name="sector_page_links",
    )

    content_type = models.CharField(
        max_length=20,
        choices=NEWS_CONTENT_TYPE_CHOICES,
        default="news",
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

        constraints = [
            models.UniqueConstraint(
                fields=["sector", "article"],
                name="unique_sector_news_article",
            )
        ]

    def __str__(self):
        return f"{self.sector} - {self.article}"


# =========================================================
# 15. ADDITIONAL LINKS
# =========================================================

class SectorAdditionalLink(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="additional_links",
    )

    title = models.CharField(max_length=200)

    url = models.URLField()

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

    def __str__(self):
        return self.title


# =========================================================
# 16. RELATED SECTORS
# =========================================================

class SectorRelatedPage(models.Model):

    sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="related_sector_selections",
    )

    related_sector = models.ForeignKey(
        SectorPage,
        on_delete=models.CASCADE,
        related_name="related_sector_reverse_selections",
    )

    ordering = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["ordering"]

        constraints = [
            models.UniqueConstraint(
                fields=["sector", "related_sector"],
                name="unique_related_sector",
            )
        ]

    def clean(self):
        if self.sector_id and self.related_sector_id:
            if self.sector_id == self.related_sector_id:
                raise ValidationError(
                    "A sector cannot be related to itself."
                )

    def __str__(self):
        return f"{self.sector} - {self.related_sector}"
