
from django.db import models
from django.core.exceptions import ValidationError
from django.utils.text import slugify


# ============================================================
# 1. PROJECT CLASSIFICATION MODELS
# ============================================================

class ProjectPriority(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)
    ordering = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["ordering", "name"]
        verbose_name = "Project Priority"
        verbose_name_plural = "Project Priorities"

    def __str__(self):
        return self.name


class ProjectSector(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)
    ordering = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["ordering", "name"]
        verbose_name = "Project Sector"
        verbose_name_plural = "Project Sectors"

    def __str__(self):
        return self.name


class SDG(models.Model):
    number = models.PositiveIntegerField(unique=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    icon = models.ImageField(
        upload_to="sdgs/",
        blank=True,
        null=True,
    )

    ordering = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["number"]
        verbose_name = "SDG"
        verbose_name_plural = "SDGs"

    def __str__(self):
        return f"SDG {self.number} - {self.title}"


class DeliveryEngine(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)
    ordering = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["ordering", "name"]
        verbose_name = "Delivery Approach"
        verbose_name_plural = "Delivery Approaches"

    def __str__(self):
        return self.name


# ============================================================
# 2. MAIN PROJECT MODEL
# ============================================================

class Project(models.Model):

    class ProjectStatus(models.TextChoices):
        PLANNED = "planned", "Planned"
        ACTIVE = "active", "Active"
        COMPLETED = "completed", "Completed"
        ARCHIVED = "archived", "Archived"

    # --------------------------------------------------------
    # BASIC INFORMATION
    # --------------------------------------------------------

    title = models.CharField(
        max_length=255,
    )

    subtitle = models.CharField(
        max_length=255,
        blank=True,
        help_text="A short phrase of 12 words or fewer.",
    )

    slug = models.SlugField(
        max_length=255,
        unique=True,
        blank=True,
        help_text="Automatically generated from the title when left blank.",
    )

    project_code = models.CharField(
        max_length=150,
        blank=True,
        help_text="MMC's internal reference or contract number.",
    )

    short_description = models.CharField(
        max_length=500,
        help_text="One outcome-focused sentence, preferably 25 words or fewer.",
    )

    # About the project
    description = models.TextField(
        blank=True,
        help_text=(
            "About the project. Recommended length: 120–150 words. "
            "Include the parent programme, donor and client."
        ),
    )

    # Hero image
    featured_image = models.ImageField(
        upload_to="projects/",
        blank=True,
        null=True,
    )

    image_alt_text = models.CharField(
        max_length=255,
        blank=True,
        help_text="Accessibility description for the hero image.",
    )

    image_caption = models.CharField(
        max_length=255,
        blank=True,
    )

    image_credit = models.CharField(
        max_length=255,
        blank=True,
        help_text="Photographer or image source credit.",
    )

    # --------------------------------------------------------
    # LEGACY CLASSIFICATION FIELDS
    # Retained to protect existing project data.
    # New admin selections will use ordered selection models.
    # --------------------------------------------------------

    priority = models.ForeignKey(
        ProjectPriority,
        on_delete=models.PROTECT,
        related_name="projects",
        blank=True,
        null=True,
        help_text="Legacy primary priority. New selections use Priority Selections.",
    )

    sectors = models.ManyToManyField(
        ProjectSector,
        blank=True,
        related_name="projects",
        help_text="Legacy sector selections.",
    )

    sdgs = models.ManyToManyField(
        SDG,
        blank=True,
        related_name="projects",
        help_text="Legacy SDG selections.",
    )

    delivery_engines = models.ManyToManyField(
        DeliveryEngine,
        blank=True,
        related_name="projects",
        help_text="Legacy delivery approach selections.",
    )

    # --------------------------------------------------------
    # PROJECT DETAILS
    # --------------------------------------------------------

    country = models.CharField(
        max_length=100,
        default="Somalia",
        help_text="Country name only. Default: Somalia.",
    )

    location = models.CharField(
        max_length=500,
        blank=True,
        help_text="Region, district or town. Multiple locations may be listed.",
    )

    start_date = models.DateField(
        blank=True,
        null=True,
        help_text="Project start date. Frontend displays month and year.",
    )

    end_date = models.DateField(
        blank=True,
        null=True,
        help_text="Leave blank if the project is ongoing.",
    )

    project_status = models.CharField(
        max_length=20,
        choices=ProjectStatus.choices,
        default=ProjectStatus.ACTIVE,
    )

    client = models.CharField(
        max_length=255,
        blank=True,
        help_text="Organisation that contracted MMC.",
    )

    donor = models.CharField(
        max_length=500,
        blank=True,
        help_text="Funding organisation. Separate multiple donors with commas.",
    )

    parent_programme = models.CharField(
        max_length=255,
        blank=True,
    )

    implementing_organisation = models.CharField(
        max_length=500,
        blank=True,
        help_text="Lead organisation and consortium partners.",
    )

    # Old field retained for existing data.
    client_donor = models.CharField(
        max_length=255,
        blank=True,
        help_text="Legacy field. Use Client and Donor for new projects.",
    )

    # --------------------------------------------------------
    # WHAT MMC DELIVERED
    # --------------------------------------------------------

    what_mmc_delivered = models.TextField(
        blank=True,
        help_text=(
            "Describe the main activities in 3–5 numbered stages "
            "and MMC's technical and operational role. "
            "Recommended maximum: 150 words."
        ),
    )

    # --------------------------------------------------------
    # BENEFICIARIES
    # --------------------------------------------------------

    direct_beneficiaries_number = models.CharField(
        max_length=100,
        blank=True,
        help_text="Number of direct beneficiaries.",
    )

    direct_beneficiaries_description = models.TextField(
        blank=True,
        help_text="Who they are, including gender or age split where available.",
    )

    indirect_beneficiaries_number = models.CharField(
        max_length=100,
        blank=True,
        help_text="Estimated number of indirect beneficiaries.",
    )

    indirect_beneficiaries_description = models.TextField(
        blank=True,
        help_text="Households or communities reached and the basis for the estimate.",
    )

    target_group_number = models.CharField(
        max_length=100,
        blank=True,
    )

    target_group_description = models.CharField(
        max_length=500,
        blank=True,
        help_text="Example: Displaced youth and women in Baidoa.",
    )

    # Legacy field retained.
    beneficiaries = models.TextField(blank=True)

    # --------------------------------------------------------
    # RESULTS AND ACHIEVEMENTS
    # --------------------------------------------------------

    achievements_and_results = models.TextField(
        blank=True,
        help_text=(
            "Describe the main results and changes, not activities. "
            "Recommended length: 100–150 words."
        ),
    )

    # Legacy fields retained for existing content.
    outcomes = models.TextField(blank=True)
    impact_summary = models.TextField(blank=True)
    success_story = models.TextField(blank=True)

    # Legacy single testimonial fields.
    testimonial = models.TextField(blank=True)
    testimonial_name = models.CharField(max_length=200, blank=True)
    testimonial_role = models.CharField(max_length=255, blank=True)

    # --------------------------------------------------------
    # EVIDENCE AND RESOURCES
    # --------------------------------------------------------

    video_url = models.URLField(
        blank=True,
        help_text="Video URL when the video has no separate page on this website.",
    )

    # Legacy report fields retained.
    baseline_report = models.FileField(
        upload_to="projects/reports/",
        blank=True,
        null=True,
    )

    final_report = models.FileField(
        upload_to="projects/reports/",
        blank=True,
        null=True,
    )

    endline_report = models.FileField(
        upload_to="projects/reports/",
        blank=True,
        null=True,
    )

    # --------------------------------------------------------
    # RELATED PROJECTS
    # --------------------------------------------------------

    related_projects = models.ManyToManyField(
        "self",
        symmetrical=False,
        blank=True,
        related_name="related_to_projects",
        help_text=(
            "Optional manual override. If empty, the frontend "
            "will recommend published projects automatically."
        ),
    )

    # --------------------------------------------------------
    # CALL TO ACTION
    # --------------------------------------------------------

    show_call_to_action = models.BooleanField(
        default=True,
        help_text="Show the site-wide 'Be Part of Meaningful Change' block.",
    )

    # --------------------------------------------------------
    # PREDECESSOR AND PUBLISHING
    # --------------------------------------------------------

    predecessor_note = models.TextField(
        blank=True,
        max_length=255,
        help_text="Short note where the project was delivered under a predecessor name.",
    )

    is_featured = models.BooleanField(
        default=False,
        help_text="Feature this project on the homepage or portfolio.",
    )

    is_published = models.BooleanField(
        default=True,
    )

    ordering = models.PositiveIntegerField(
        default=0,
        help_text="Controls portfolio order and previous/next project navigation.",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = [
            "-is_featured",
            "ordering",
            "-start_date",
            "title",
        ]

        verbose_name = "Project"
        verbose_name_plural = "Projects"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        # Generate slug only when it is empty.
        # Existing published slugs will not be automatically changed.
        if not self.slug:
            base_slug = slugify(self.title)[:240] or "project"
            candidate = base_slug
            counter = 2

            while Project.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                suffix = f"-{counter}"
                candidate = f"{base_slug[:255 - len(suffix)]}{suffix}"
                counter += 1

            self.slug = candidate

        super().save(*args, **kwargs)

    def clean(self):
        super().clean()

        if self.start_date and self.end_date:
            if self.end_date < self.start_date:
                raise ValidationError({
                    "end_date": "End date cannot be earlier than start date."
                })

    # --------------------------------------------------------
    # ORDERED CLASSIFICATION HELPERS
    # --------------------------------------------------------

    @property
    def ordered_priorities(self):
        selections = list(
            self.priority_selections.select_related("priority").all()
        )

        if selections:
            return [item.priority for item in selections]

        return [self.priority] if self.priority_id else []

    @property
    def primary_priority(self):
        priorities = self.ordered_priorities
        return priorities[0] if priorities else None

    @property
    def ordered_sectors(self):
        selections = list(
            self.sector_selections.select_related("sector").all()
        )

        if selections:
            return [item.sector for item in selections]

        return list(self.sectors.all())

    @property
    def primary_sector(self):
        sectors = self.ordered_sectors
        return sectors[0] if sectors else None

    @property
    def ordered_delivery_engines(self):
        selections = list(
            self.delivery_engine_selections.select_related("delivery_engine").all()
        )

        if selections:
            return [item.delivery_engine for item in selections]

        return list(self.delivery_engines.all())

    @property
    def primary_delivery_engine(self):
        engines = self.ordered_delivery_engines
        return engines[0] if engines else None

    @property
    def ordered_sdgs(self):
        selections = list(
            self.sdg_selections.select_related("sdg").all()
        )

        if selections:
            return [item.sdg for item in selections]

        return list(self.sdgs.all())

    # --------------------------------------------------------
    # FRONTEND DISPLAY HELPERS
    # --------------------------------------------------------

    @property
    def public_status_display(self):
        # Buyer requires Active to appear as Ongoing on the website.
        if self.project_status == self.ProjectStatus.ACTIVE:
            return "Ongoing"

        return self.get_project_status_display()

    @property
    def duration_label(self):
        if not self.start_date:
            return ""

        start = self.start_date.strftime("%B %Y")

        if not self.end_date:
            return f"{start} – Ongoing"

        end = self.end_date.strftime("%B %Y")

        return f"{start} – {end}"


# ============================================================
# 3. ORDERED PROJECT CLASSIFICATION SELECTIONS
# ============================================================

class ProjectPrioritySelection(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="priority_selections",
    )

    priority = models.ForeignKey(
        ProjectPriority,
        on_delete=models.PROTECT,
        related_name="project_selections",
    )

    ordering = models.PositiveIntegerField(
        default=0,
        help_text="Lower number appears first and becomes the primary priority.",
    )

    class Meta:
        ordering = ["ordering", "id"]
        unique_together = ("project", "priority")
        verbose_name = "Project Priority Selection"
        verbose_name_plural = "Project Priority Selections"

    def __str__(self):
        return f"{self.project.title} - {self.priority.name}"


class ProjectSectorSelection(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="sector_selections",
    )

    sector = models.ForeignKey(
        ProjectSector,
        on_delete=models.PROTECT,
        related_name="project_selections",
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering", "id"]
        unique_together = ("project", "sector")
        verbose_name = "Project Sector Selection"
        verbose_name_plural = "Project Sector Selections"

    def __str__(self):
        return f"{self.project.title} - {self.sector.name}"


class ProjectDeliveryEngineSelection(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="delivery_engine_selections",
    )

    delivery_engine = models.ForeignKey(
        DeliveryEngine,
        on_delete=models.PROTECT,
        related_name="project_selections",
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering", "id"]
        unique_together = ("project", "delivery_engine")
        verbose_name = "Project Delivery Approach Selection"
        verbose_name_plural = "Project Delivery Approach Selections"

    def __str__(self):
        return f"{self.project.title} - {self.delivery_engine.name}"


class ProjectSDGSelection(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="sdg_selections",
    )

    sdg = models.ForeignKey(
        SDG,
        on_delete=models.PROTECT,
        related_name="project_selections",
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering", "id"]
        unique_together = ("project", "sdg")
        verbose_name = "Project SDG Selection"
        verbose_name_plural = "Project SDG Selections"

    def __str__(self):
        return f"{self.project.title} - {self.sdg}"


# ============================================================
# 4. PROJECT AT A GLANCE
# ============================================================

class ProjectAtGlanceItem(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="at_a_glance_items",
    )

    number = models.CharField(
        max_length=100,
        help_text="Example: 190, 52, 34 or 17+.",
    )

    label = models.CharField(
        max_length=200,
        help_text="Short figure label. Do not enter a full sentence.",
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering", "id"]
        verbose_name = "At a Glance Figure"
        verbose_name_plural = "At a Glance Figures"

    def __str__(self):
        return f"{self.number} - {self.label}"


# ============================================================
# 5. PROJECT ACTIVITY PHOTOS
# ============================================================

class ProjectActivityPhoto(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="activity_photos",
    )

    image = models.ImageField(
        upload_to="projects/activity/",
    )

    caption = models.CharField(
        max_length=255,
        blank=True,
    )

    credit = models.CharField(
        max_length=255,
        blank=True,
    )

    alt_text = models.CharField(
        max_length=255,
        blank=True,
        help_text="Accessibility description of the activity photo.",
    )

    consent_confirmed = models.BooleanField(
        default=False,
        help_text="Confirm informed consent before publishing this image.",
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering", "id"]
        verbose_name = "Project Activity Photo"
        verbose_name_plural = "Project Activity Photos"

    def __str__(self):
        return f"Activity photo - {self.project.title}"


# ============================================================
# 6. PROJECT TESTIMONIALS AND QUOTES
# ============================================================

class ProjectTestimonial(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="testimonials",
    )

    quote = models.TextField()

    name = models.CharField(
        max_length=200,
    )

    role = models.CharField(
        max_length=255,
        blank=True,
    )

    story_url = models.URLField(
        blank=True,
        help_text="Optional URL for Read the full story.",
    )

    consent_confirmed = models.BooleanField(
        default=False,
        help_text="Confirm permission to publish this person's quote and identity.",
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering", "id"]
        verbose_name = "Project Testimonial"
        verbose_name_plural = "Project Testimonials"

    def __str__(self):
        return f"{self.name} - {self.project.title}"


# ============================================================
# 7. PROJECT PHOTO GALLERY
# ============================================================

class ProjectGalleryImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="gallery_images",
    )

    image = models.ImageField(
        upload_to="projects/gallery/",
    )

    caption = models.CharField(
        max_length=255,
        blank=True,
    )

    credit = models.CharField(
        max_length=255,
        blank=True,
    )

    alt_text = models.CharField(
        max_length=255,
        blank=True,
    )

    consent_confirmed = models.BooleanField(
        default=False,
        help_text="Confirm informed consent before publishing this image.",
    )

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering", "id"]
        verbose_name = "Project Gallery Image"
        verbose_name_plural = "Project Gallery Images"

    def __str__(self):
        return f"Gallery image - {self.project.title}"


# ============================================================
# 8. PROJECT ADDITIONAL LINKS
# ============================================================

class ProjectAdditionalLink(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="additional_links",
    )

    title = models.CharField(
        max_length=200,
    )

    url = models.URLField()

    ordering = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["ordering", "id"]
        verbose_name = "Project Additional Link"
        verbose_name_plural = "Project Additional Links"

    def __str__(self):
        return f"{self.title} - {self.project.title}"


# ============================================================
# 9. PRIORITY ACTIONS
# ============================================================

class PriorityAction(models.Model):
    """
    Areas of focus and action under each strategic priority.
    """

    priority = models.ForeignKey(
        "pages.StrategicPriority",
        on_delete=models.CASCADE,
        related_name="actions",
    )

    title = models.CharField(max_length=250)
    description = models.TextField(blank=True)
    ordering = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["priority", "ordering", "title"]
        verbose_name = "Priority Action"
        verbose_name_plural = "Priority Actions"

    def __str__(self):
        return f"{self.priority.name} - {self.title}"


# ============================================================
# 10. WHAT WE DO PAGE
# ============================================================

class WhatWeDoPage(models.Model):
    """
    Main CMS content for the What We Do page.
    """

    title = models.CharField(
        max_length=200,
        default="What We Do",
    )

    subtitle = models.CharField(
        max_length=300,
        default="From humanitarian action to resilience, opportunity and self-reliance.",
    )

    why_mmc_title = models.CharField(
        max_length=200,
        default="Why MMC Exists",
    )

    why_mmc_content = models.TextField()

    model_title = models.CharField(
        max_length=200,
        default="The MMC Model of Change 2026-2030",
    )

    model_description = models.TextField()

    priorities_intro = models.TextField(blank=True)
    delivery_intro = models.TextField(blank=True)

    commitments_title = models.CharField(
        max_length=200,
        default="Cross-Cutting Commitments",
    )

    commitments_intro = models.TextField(blank=True)

    is_published = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "What We Do Page"
        verbose_name_plural = "What We Do Page"

    def __str__(self):
        return self.title


# ============================================================
# 11. CROSS-CUTTING COMMITMENTS
# ============================================================

class CrossCuttingCommitment(models.Model):
    """
    Organisation-wide standards applied across all MMC work.
    """

    title = models.CharField(max_length=200)
    standard = models.TextField()

    icon = models.CharField(
        max_length=100,
        blank=True,
        help_text="Optional icon name/class for the frontend.",
    )

    ordering = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["ordering", "title"]
        verbose_name = "Cross-Cutting Commitment"
        verbose_name_plural = "Cross-Cutting Commitments"

    def __str__(self):
        return self.title


# ============================================================
# 12. ORGANISATION-WIDE IMPACT METRICS
# ============================================================

class ImpactMetric(models.Model):
    """
    Verified organisation-wide impact statistics managed from Django Admin.
    """

    title = models.CharField(
        max_length=200,
        help_text="Example: People reached through our programmes",
    )

    value = models.CharField(
        max_length=100,
        help_text="Enter a verified value, e.g. 12500 or 12,500+",
    )

    unit = models.CharField(
        max_length=100,
        blank=True,
        help_text="Optional unit, e.g. people, communities, projects",
    )

    description = models.TextField(
        blank=True,
        help_text="Explain what the metric measures and its context.",
    )

    icon = models.CharField(
        max_length=100,
        blank=True,
        help_text="Optional icon name for frontend use.",
    )

    source_note = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional source or verification reference.",
    )

    reporting_period = models.CharField(
        max_length=100,
        blank=True,
        help_text="Example: 2025 or January–December 2025",
    )

    priority = models.ForeignKey(
    "pages.StrategicPriority",
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="impact_metrics",
    verbose_name="Strategic Priority",
    )

    ordering = models.PositiveIntegerField(default=0)

    is_published = models.BooleanField(
        default=False,
        help_text="Publish only after the figure has been verified.",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["ordering", "title"]
        verbose_name = "Impact Metric"
        verbose_name_plural = "Impact Metrics"

    def __str__(self):
        return f"{self.title}: {self.value}"
