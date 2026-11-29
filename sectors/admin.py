
from django.contrib import admin
from django.utils.html import format_html

from .models import (
    SectorPage,
    SectorPriority,
    SectorPagePriority,
    SectorDeliveryApproach,
    SectorPageDeliveryApproach,
    SectorSDG,
    SectorPageSDG,
    SectorHeadlineStatistic,
    SectorAim,
    SectorIntervention,
    SectorBeneficiaryGroup,
    SectorLocation,
    SectorPageLocation,
    SectorImpactStatistic,
    SectorPartner,
    SectorProjectLink,
    SectorPublicationLink,
    SectorNewsLink,
    SectorAdditionalLink,
    SectorRelatedPage,
)


# =========================================================
# 1. SECTOR PAGE INLINES
# =========================================================

class SectorPagePriorityInline(admin.TabularInline):
    model = SectorPagePriority
    extra = 0
    raw_id_fields = ("priority",)
    fields = ("priority", "ordering")
    ordering = ("ordering",)
    verbose_name = "Sector Priority"
    verbose_name_plural = "Sector Priorities"


class SectorPageDeliveryApproachInline(admin.TabularInline):
    model = SectorPageDeliveryApproach
    extra = 0
    raw_id_fields = ("delivery_approach",)
    fields = ("delivery_approach", "ordering")
    ordering = ("ordering",)
    verbose_name = "Delivery Approach"
    verbose_name_plural = "Delivery Approaches"


class SectorPageSDGInline(admin.TabularInline):
    model = SectorPageSDG
    extra = 0
    raw_id_fields = ("sdg",)
    fields = ("sdg", "ordering")
    ordering = ("ordering",)
    verbose_name = "Sustainable Development Goal"
    verbose_name_plural = "Sustainable Development Goals"


class SectorHeadlineStatisticInline(admin.TabularInline):
    model = SectorHeadlineStatistic
    extra = 0
    max_num = 3
    fields = ("number", "label", "source", "year", "ordering")
    ordering = ("ordering",)


class SectorAimInline(admin.TabularInline):
    model = SectorAim
    extra = 0
    max_num = 3
    raw_id_fields = ("priority",)
    fields = ("title", "text", "priority", "ordering")
    ordering = ("ordering",)


class SectorInterventionInline(admin.TabularInline):
    model = SectorIntervention
    extra = 0
    max_num = 6
    fields = ("icon", "title", "line", "ordering")
    ordering = ("ordering",)


class SectorBeneficiaryGroupInline(admin.TabularInline):
    model = SectorBeneficiaryGroup
    extra = 0
    min_num = 3
    max_num = 6
    fields = ("title", "ordering")
    ordering = ("ordering",)


class SectorPageLocationInline(admin.TabularInline):
    model = SectorPageLocation
    extra = 0
    raw_id_fields = ("location",)
    fields = ("location", "ordering")
    ordering = ("ordering",)


class SectorImpactStatisticInline(admin.TabularInline):
    model = SectorImpactStatistic
    extra = 0
    max_num = 4
    fields = ("number", "label", "period", "source", "ordering")
    ordering = ("ordering",)


class SectorPartnerInline(admin.TabularInline):
    model = SectorPartner
    extra = 0
    fields = ("name", "logo", "website", "ordering")
    ordering = ("ordering",)


class SectorProjectLinkInline(admin.TabularInline):
    model = SectorProjectLink
    extra = 0
    raw_id_fields = ("project",)
    fields = ("project", "is_featured", "ordering")
    ordering = ("ordering",)


class SectorPublicationLinkInline(admin.TabularInline):
    model = SectorPublicationLink
    extra = 0
    raw_id_fields = ("publication",)
    fields = ("publication", "ordering")
    ordering = ("ordering",)


class SectorNewsLinkInline(admin.TabularInline):
    model = SectorNewsLink
    extra = 0
    raw_id_fields = ("article",)
    fields = ("article", "content_type", "ordering")
    ordering = ("ordering",)


class SectorAdditionalLinkInline(admin.TabularInline):
    model = SectorAdditionalLink
    extra = 0
    fields = ("title", "url", "ordering")
    ordering = ("ordering",)


class SectorRelatedPageInline(admin.TabularInline):
    model = SectorRelatedPage

    fk_name = "sector"

    extra = 0
    max_num = 3

    raw_id_fields = ("related_sector",)

    fields = (
        "related_sector",
        "ordering",
    )

    ordering = ("ordering",)


# =========================================================
# 2. MAIN SECTOR PAGE ADMIN
# =========================================================

@admin.register(SectorPage)
class SectorPageAdmin(admin.ModelAdmin):

    list_display = (
        "sector_name",
        "slug",
        "status",
        "priority_summary",
        "ordering",
        "is_published",
        "last_reviewed",
        "review_status",
    )

    list_filter = (
        "is_published",
        "status",
        "last_reviewed",
    )

    search_fields = (
        "sector_name",
        "slug",
        "subtitle",
        "short_statement",
        "client",
        "donor",
    )

    list_editable = (
        "ordering",
        "is_published",
    )

    prepopulated_fields = {}

    readonly_fields = (
        "created_at",
        "updated_at",
        "preview",
    )

    ordering = (
        "ordering",
        "sector_name",
    )

    save_on_top = True

    inlines = [
        SectorPagePriorityInline,
        SectorPageDeliveryApproachInline,
        SectorPageSDGInline,
        SectorHeadlineStatisticInline,
        SectorAimInline,
        SectorInterventionInline,
        SectorBeneficiaryGroupInline,
        SectorPageLocationInline,
        SectorImpactStatisticInline,
        SectorPartnerInline,
        SectorProjectLinkInline,
        SectorPublicationLinkInline,
        SectorNewsLinkInline,
        SectorAdditionalLinkInline,
        SectorRelatedPageInline,
    ]

    fieldsets = (

        ("1. Basic Information", {
            "fields": (
                "sector_name",
                "slug",
                "subtitle",
                "short_statement",
                "icon",
            )
        }),

        ("2. Hero Image", {
            "fields": (
                "hero_image",
                "hero_image_alt",
                "hero_image_caption",
                "hero_image_credit",
            )
        }),

        ("3. Hero Details", {
            "fields": (
                "status",
                "duration",
                "client",
                "donor",
            )
        }),

        ("4. Why It Matters", {
            "fields": (
                "why_it_matters",
            )
        }),

        ("5. How We Deliver", {
            "fields": (
                "direct_implementation",
                "advisory_expertise",
                "advocacy",
            )
        }),

        ("6. Featured Projects Settings", {
            "fields": (
                "use_manual_featured_projects",
            )
        }),

        ("7. Sector Support Section", {
            "fields": (
                "show_support_box",
                "support_text",
            )
        }),

        ("8. Publishing and Review", {
            "fields": (
                "ordering",
                "is_published",
                "last_reviewed",
            )
        }),

        ("9. Preview and Timestamps", {
            "fields": (
                "preview",
                "created_at",
                "updated_at",
            )
        }),
    )

    @admin.display(description="Priorities")
    def priority_summary(self, obj):
        priorities = obj.priority_selections.select_related(
            "priority"
        ).all()

        names = [
            item.priority.get_name_display()
            for item in priorities
        ]

        return ", ".join(names) if names else "—"

    @admin.display(description="Review Status")
    def review_status(self, obj):
        if obj.last_reviewed:
            return format_html(
                '<span style="color:green;">Reviewed: {}</span>',
                obj.last_reviewed.strftime("%d %b %Y"),
            )

        return format_html(
            '<span style="color:#d97706;">Not reviewed</span>'
        )

    @admin.display(description="Public Page")
    def preview(self, obj):
        if obj and obj.pk and obj.slug:
            return format_html(
                '<a href="{}" target="_blank" '
                'style="font-weight:600;">Open Sector Page ↗</a>',
                obj.get_absolute_url(),
            )

        return "Save the sector page first to preview."


# =========================================================
# 3. SECTOR PRIORITY ADMIN
# =========================================================

@admin.register(SectorPriority)
class SectorPriorityAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "accent_color",
        "ordering",
    )

    list_editable = (
        "accent_color",
        "ordering",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "ordering",
    )


# =========================================================
# 4. DELIVERY APPROACH ADMIN
# =========================================================

@admin.register(SectorDeliveryApproach)
class SectorDeliveryApproachAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "ordering",
    )

    list_editable = (
        "ordering",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "ordering",
    )


# =========================================================
# 5. SDG ADMIN
# =========================================================

@admin.register(SectorSDG)
class SectorSDGAdmin(admin.ModelAdmin):

    list_display = (
        "number",
        "title",
        "icon_name",
    )

    list_display_links = (
        "number",
        "title",
    )

    search_fields = (
        "title",
        "icon_name",
    )

    ordering = (
        "number",
    )


# =========================================================
# 6. LOCATION ADMIN
# =========================================================

@admin.register(SectorLocation)
class SectorLocationAdmin(admin.ModelAdmin):

    list_display = (
        "name",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "name",
    )
