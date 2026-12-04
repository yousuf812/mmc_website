
from django.contrib import admin
from django import forms
from django.contrib.admin.widgets import FilteredSelectMultiple
from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import Q

from .models import (
    DeliveryEngine,
    Project,
    ProjectPriority,
    ProjectSector,
    SDG,
    PriorityAction,
    WhatWeDoPage,
    CrossCuttingCommitment,
    ImpactMetric,
    ProjectPrioritySelection,
    ProjectSectorSelection,
    ProjectDeliveryEngineSelection,
    ProjectSDGSelection,
    ProjectAtGlanceItem,
    ProjectActivityPhoto,
    ProjectTestimonial,
    ProjectGalleryImage,
    ProjectAdditionalLink,
)


# ============================================================
# 1. PROJECT ADMIN FORM
# Ordered two-box selectors for classification
# ============================================================

class ProjectAdminForm(forms.ModelForm):

    priorities = forms.ModelMultipleChoiceField(
        queryset=ProjectPriority.objects.filter(is_active=True),
        required=False,
        label="Priority",
        help_text="Select priorities. The first selected priority is the primary priority.",
        widget=FilteredSelectMultiple("Priorities", is_stacked=False),
    )

    project_sectors = forms.ModelMultipleChoiceField(
        queryset=ProjectSector.objects.filter(is_active=True),
        required=False,
        label="Sector",
        help_text="Select sectors. The first selected sector is the primary sector.",
        widget=FilteredSelectMultiple("Sectors", is_stacked=False),
    )

    delivery_approaches = forms.ModelMultipleChoiceField(
        queryset=DeliveryEngine.objects.filter(is_active=True),
        required=False,
        label="Delivery approach / engine",
        help_text="Select delivery approaches in display order.",
        widget=FilteredSelectMultiple("Delivery approaches", is_stacked=False),
    )

    project_sdgs = forms.ModelMultipleChoiceField(
        queryset=SDG.objects.filter(is_active=True),
        required=False,
        label="SDGs",
        help_text="Select only the SDGs directly supported by this project.",
        widget=FilteredSelectMultiple("SDGs", is_stacked=False),
    )

    class Meta:
        model = Project
        fields = "__all__"

        # These old fields are retained in the database.
        # New editors use the ordered selection fields above.
        exclude = (
            "priority",
            "sectors",
            "sdgs",
            "delivery_engines",
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        project = self.instance

        # Keep inactive classifications visible when already
        # assigned to an existing project.
        if project and project.pk:

            priority_ids = [
                item.pk for item in project.ordered_priorities
            ]

            sector_ids = [
                item.pk for item in project.ordered_sectors
            ]

            delivery_ids = [
                item.pk for item in project.ordered_delivery_engines
            ]

            sdg_ids = [
                item.pk for item in project.ordered_sdgs
            ]

            self.fields["priorities"].queryset = (
                ProjectPriority.objects.filter(
                    Q(is_active=True) | Q(pk__in=priority_ids)
                ).distinct()
            )

            self.fields["project_sectors"].queryset = (
                ProjectSector.objects.filter(
                    Q(is_active=True) | Q(pk__in=sector_ids)
                ).distinct()
            )

            self.fields["delivery_approaches"].queryset = (
                DeliveryEngine.objects.filter(
                    Q(is_active=True) | Q(pk__in=delivery_ids)
                ).distinct()
            )

            self.fields["project_sdgs"].queryset = (
                SDG.objects.filter(
                    Q(is_active=True) | Q(pk__in=sdg_ids)
                ).distinct()
            )

            self.initial["priorities"] = project.ordered_priorities
            self.initial["project_sectors"] = project.ordered_sectors
            self.initial["delivery_approaches"] = project.ordered_delivery_engines
            self.initial["project_sdgs"] = project.ordered_sdgs

        # Do not allow a project to be selected as its own related project.
        if project and project.pk:
            self.fields["related_projects"].queryset = (
                Project.objects.exclude(pk=project.pk)
            )

    class Media:
        js = (
            "admin/js/project_ordered_select.js",
        )


# ============================================================
# 2. INLINE FORMS
# Consent validation for new or changed material
# ============================================================

class ProjectActivityPhotoForm(forms.ModelForm):

    class Meta:
        model = ProjectActivityPhoto
        fields = "__all__"

    def clean(self):
        cleaned_data = super().clean()

        image = cleaned_data.get("image")
        consent = cleaned_data.get("consent_confirmed")

        if (
            image
            and not consent
            and (
                not self.instance.pk
                or "image" in self.changed_data
            )
        ):
            raise ValidationError(
                "Confirm informed consent before uploading or changing this photo."
            )

        return cleaned_data


class ProjectGalleryImageForm(forms.ModelForm):

    class Meta:
        model = ProjectGalleryImage
        fields = "__all__"

    def clean(self):
        cleaned_data = super().clean()

        image = cleaned_data.get("image")
        consent = cleaned_data.get("consent_confirmed")

        if (
            image
            and not consent
            and (
                not self.instance.pk
                or "image" in self.changed_data
            )
        ):
            raise ValidationError(
                "Confirm informed consent before uploading or changing this image."
            )

        return cleaned_data


class ProjectTestimonialForm(forms.ModelForm):

    class Meta:
        model = ProjectTestimonial
        fields = "__all__"

    def clean(self):
        cleaned_data = super().clean()

        quote = cleaned_data.get("quote")
        consent = cleaned_data.get("consent_confirmed")

        if (
            quote
            and not consent
            and (
                not self.instance.pk
                or "quote" in self.changed_data
                or "name" in self.changed_data
            )
        ):
            raise ValidationError(
                "Confirm permission before adding or changing a testimonial."
            )

        return cleaned_data


# ============================================================
# 3. PROJECT INLINE MODELS
# ============================================================

class ProjectAtGlanceItemInline(admin.TabularInline):
    model = ProjectAtGlanceItem
    extra = 0
    fields = (
        "number",
        "label",
        "ordering",
    )
    ordering = ("ordering", "id")
    verbose_name = "At a Glance Figure"
    verbose_name_plural = "At a Glance Figures"


class ProjectActivityPhotoInline(admin.TabularInline):
    model = ProjectActivityPhoto
    form = ProjectActivityPhotoForm
    extra = 0
    fields = (
        "image",
        "caption",
        "credit",
        "alt_text",
        "consent_confirmed",
        "ordering",
    )
    ordering = ("ordering", "id")
    verbose_name = "Activity Photo"
    verbose_name_plural = "Activity Photos"


class ProjectTestimonialInline(admin.StackedInline):
    model = ProjectTestimonial
    form = ProjectTestimonialForm
    extra = 0
    fields = (
        "quote",
        "name",
        "role",
        "story_url",
        "consent_confirmed",
        "ordering",
    )
    ordering = ("ordering", "id")
    verbose_name = "Quote / Testimony"
    verbose_name_plural = "Quotes and Testimonies"


class ProjectGalleryImageInline(admin.TabularInline):
    model = ProjectGalleryImage
    form = ProjectGalleryImageForm
    extra = 0
    fields = (
        "image",
        "caption",
        "credit",
        "alt_text",
        "consent_confirmed",
        "ordering",
    )
    ordering = ("ordering", "id")
    verbose_name = "Gallery Image"
    verbose_name_plural = "Photo Gallery"


class ProjectAdditionalLinkInline(admin.TabularInline):
    model = ProjectAdditionalLink
    extra = 0
    fields = (
        "title",
        "url",
        "ordering",
    )
    ordering = ("ordering", "id")
    verbose_name = "Additional Link"
    verbose_name_plural = "Additional Links"


# ============================================================
# 4. CLASSIFICATION MASTER DATA ADMIN
# ============================================================

@admin.register(ProjectPriority)
class ProjectPriorityAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "ordering",
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "name",
        "description",
    )

    ordering = (
        "ordering",
        "name",
    )


@admin.register(ProjectSector)
class ProjectSectorAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "ordering",
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "name",
        "description",
    )

    ordering = (
        "ordering",
        "name",
    )


@admin.register(SDG)
class SDGAdmin(admin.ModelAdmin):

    list_display = (
        "number",
        "title",
        "ordering",
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "title",
        "description",
    )

    ordering = (
        "number",
    )


@admin.register(DeliveryEngine)
class DeliveryEngineAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "ordering",
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "name",
        "description",
    )

    ordering = (
        "ordering",
        "name",
    )


# ============================================================
# 5. PROJECT ADMIN
# ============================================================

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    form = ProjectAdminForm

    list_display = (
        "title",
        "primary_priority_display",
        "primary_sector_display",
        "client",
        "country",
        "public_status_display",
        "is_featured",
        "is_published",
        "ordering",
    )

    list_filter = (
        "project_status",
        "is_featured",
        "is_published",
        "show_call_to_action",
        "country",
        "priority_selections__priority",
        "sector_selections__sector",
        "delivery_engine_selections__delivery_engine",
        "sdg_selections__sdg",
    )

    search_fields = (
        "title",
        "subtitle",
        "project_code",
        "short_description",
        "description",
        "location",
        "country",
        "client",
        "donor",
        "parent_programme",
        "implementing_organisation",
        "achievements_and_results",
    )

    prepopulated_fields = {
        "slug": ("title",),
    }

    filter_horizontal = (
        "related_projects",
    )

    date_hierarchy = "start_date"

    ordering = (
        "-is_featured",
        "ordering",
        "-start_date",
        "title",
    )

    list_per_page = 25

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    inlines = (
        ProjectAtGlanceItemInline,
        ProjectActivityPhotoInline,
        ProjectTestimonialInline,
        ProjectGalleryImageInline,
        ProjectAdditionalLinkInline,
    )

    fieldsets = (

        # ----------------------------------------------------
        # 1. BASIC INFORMATION
        # ----------------------------------------------------

        (
            "1. Basic Information",
            {
                "fields": (
                    "title",
                    "subtitle",
                    "slug",
                    "project_code",
                    "short_description",
                    "description",
                    (
                        "featured_image",
                        "image_alt_text",
                    ),
                    (
                        "image_caption",
                        "image_credit",
                    ),
                )
            },
        ),

        # ----------------------------------------------------
        # 2. CLASSIFICATION AND FILTERING
        # ----------------------------------------------------

        (
            "2. Classification and Filtering",
            {
                "description": (
                    "Use the two-box selectors. Move selected items "
                    "to the right box. Their order determines the "
                    "primary classification and display order."
                ),
                "fields": (
                    "priorities",
                    "project_sectors",
                    "delivery_approaches",
                    "project_sdgs",
                )
            },
        ),

        # ----------------------------------------------------
        # 3. PROJECT DETAILS
        # ----------------------------------------------------

        (
            "3. Project Details",
            {
                "fields": (
                    "country",
                    "location",
                    (
                        "start_date",
                        "end_date",
                    ),
                    "project_status",
                    "client",
                    "donor",
                    "parent_programme",
                    "implementing_organisation",
                )
            },
        ),

        # ----------------------------------------------------
        # 4. WHAT MMC DELIVERED
        # ----------------------------------------------------

        (
            "4. What MMC Delivered",
            {
                "fields": (
                    "what_mmc_delivered",
                )
            },
        ),

        # ----------------------------------------------------
        # 5. WHO BENEFITED
        # ----------------------------------------------------

        (
            "5. Who Benefited",
            {
                "fields": (
                    (
                        "direct_beneficiaries_number",
                        "direct_beneficiaries_description",
                    ),
                    (
                        "indirect_beneficiaries_number",
                        "indirect_beneficiaries_description",
                    ),
                    (
                        "target_group_number",
                        "target_group_description",
                    ),
                )
            },
        ),

        # ----------------------------------------------------
        # 6. RESULTS AND ACHIEVEMENTS
        # ----------------------------------------------------

        (
            "6. Results and Achievements",
            {
                "fields": (
                    "achievements_and_results",
                )
            },
        ),

        # ----------------------------------------------------
        # 7. EVIDENCE AND RESOURCES
        # ----------------------------------------------------

        (
            "7. Evidence and Resources",
            {
                "fields": (
                    "video_url",
                    (
                        "baseline_report",
                        "final_report",
                        "endline_report",
                    ),
                )
            },
        ),

        # ----------------------------------------------------
        # 8. RELATED PROJECTS
        # ----------------------------------------------------

        (
            "8. Related Projects",
            {
                "fields": (
                    "related_projects",
                )
            },
        ),

        # ----------------------------------------------------
        # 9. CALL TO ACTION
        # ----------------------------------------------------

        (
            "9. Call to Action",
            {
                "fields": (
                    "show_call_to_action",
                )
            },
        ),

        # ----------------------------------------------------
        # 10. PREDECESSOR AND PUBLISHING
        # ----------------------------------------------------

        (
            "10. Predecessor and Publishing",
            {
                "fields": (
                    "predecessor_note",
                    "is_featured",
                    "is_published",
                    "ordering",
                )
            },
        ),

        # ----------------------------------------------------
        # LEGACY CONTENT
        # Existing old data is retained and remains editable.
        # ----------------------------------------------------

        (
            "Legacy Content (Existing Project Data)",
            {
                "classes": (
                    "collapse",
                ),
                "fields": (
                    "client_donor",
                    "outcomes",
                    "impact_summary",
                    "beneficiaries",
                    "success_story",
                    "testimonial",
                    "testimonial_name",
                    "testimonial_role",
                )
            },
        ),

        # ----------------------------------------------------
        # SYSTEM INFORMATION
        # ----------------------------------------------------

        (
            "System Information",
            {
                "classes": (
                    "collapse",
                ),
                "fields": (
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )

    @admin.display(
        description="Primary Priority",
        ordering="priority__name",
    )
    def primary_priority_display(self, obj):
        priority = obj.primary_priority
        return priority.name if priority else "—"

    @admin.display(
        description="Primary Sector",
    )
    def primary_sector_display(self, obj):
        sector = obj.primary_sector
        return sector.name if sector else "—"

    @admin.display(
        description="Public Status",
    )
    def public_status_display(self, obj):
        return obj.public_status_display

    # --------------------------------------------------------
    # SAVE ORDERED CLASSIFICATIONS
    # --------------------------------------------------------

    def save_related(self, request, form, formsets, change):

        super().save_related(request, form, formsets, change)

        project = form.instance

        def ordered_objects(field_name):
            selected_objects = form.cleaned_data.get(field_name, [])

            object_map = {
                str(obj.pk): obj
                for obj in selected_objects
            }

            posted_ids = request.POST.getlist(
                form.add_prefix(field_name)
            )

            ordered = [
                object_map[pk]
                for pk in posted_ids
                if pk in object_map
            ]

            # Include any valid selected values not present
            # in the submitted order list.
            already_added = {obj.pk for obj in ordered}

            for obj in selected_objects:
                if obj.pk not in already_added:
                    ordered.append(obj)
                    already_added.add(obj.pk)

            return ordered

        with transaction.atomic():

            selected_priorities = ordered_objects("priorities")
            selected_sectors = ordered_objects("project_sectors")
            selected_delivery = ordered_objects("delivery_approaches")
            selected_sdgs = ordered_objects("project_sdgs")

            # Delete old ordered selections.
            project.priority_selections.all().delete()
            project.sector_selections.all().delete()
            project.delivery_engine_selections.all().delete()
            project.sdg_selections.all().delete()

            # Save ordered Priority selections.
            ProjectPrioritySelection.objects.bulk_create([
                ProjectPrioritySelection(
                    project=project,
                    priority=obj,
                    ordering=index,
                )
                for index, obj in enumerate(selected_priorities)
            ])

            # Save ordered Sector selections.
            ProjectSectorSelection.objects.bulk_create([
                ProjectSectorSelection(
                    project=project,
                    sector=obj,
                    ordering=index,
                )
                for index, obj in enumerate(selected_sectors)
            ])

            # Save ordered Delivery Approach selections.
            ProjectDeliveryEngineSelection.objects.bulk_create([
                ProjectDeliveryEngineSelection(
                    project=project,
                    delivery_engine=obj,
                    ordering=index,
                )
                for index, obj in enumerate(selected_delivery)
            ])

            # Save ordered SDG selections.
            ProjectSDGSelection.objects.bulk_create([
                ProjectSDGSelection(
                    project=project,
                    sdg=obj,
                    ordering=index,
                )
                for index, obj in enumerate(selected_sdgs)
            ])

            # Synchronise legacy fields for compatibility
            # with existing code and templates.
            project.priority = (
                selected_priorities[0]
                if selected_priorities
                else None
            )

            project.sectors.set(selected_sectors)
            project.delivery_engines.set(selected_delivery)
            project.sdgs.set(selected_sdgs)

            project.save(update_fields=["priority"])


# ============================================================
# 6. WHAT WE DO PAGE ADMIN
# ============================================================

@admin.register(WhatWeDoPage)
class WhatWeDoPageAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "is_published",
        "updated_at",
    )

    list_filter = (
        "is_published",
    )

    search_fields = (
        "title",
        "subtitle",
        "why_mmc_content",
        "model_description",
    )

    fieldsets = (
        (
            "Page Header",
            {
                "fields": (
                    "title",
                    "subtitle",
                    "is_published",
                )
            },
        ),
        (
            "Why MMC Exists",
            {
                "fields": (
                    "why_mmc_title",
                    "why_mmc_content",
                )
            },
        ),
        (
            "MMC Model of Change",
            {
                "fields": (
                    "model_title",
                    "model_description",
                )
            },
        ),
        (
            "Strategic Priorities",
            {
                "fields": (
                    "priorities_intro",
                )
            },
        ),
        (
            "Delivery Approaches",
            {
                "fields": (
                    "delivery_intro",
                )
            },
        ),
        (
            "Cross-Cutting Commitments",
            {
                "fields": (
                    "commitments_title",
                    "commitments_intro",
                )
            },
        ),
    )


# ============================================================
# 7. PRIORITY ACTION ADMIN
# ============================================================

@admin.register(PriorityAction)
class PriorityActionAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "priority",
        "ordering",
        "is_published",
    )

    list_filter = (
        "priority",
        "is_published",
    )

    search_fields = (
        "title",
        "description",
        "priority__name",
    )

    ordering = (
        "priority",
        "ordering",
        "title",
    )

    fieldsets = (
        (
            "Priority Action",
            {
                "fields": (
                    "priority",
                    "title",
                    "description",
                )
            },
        ),
        (
            "Publishing",
            {
                "fields": (
                    "ordering",
                    "is_published",
                )
            },
        ),
    )


# ============================================================
# 8. CROSS-CUTTING COMMITMENT ADMIN
# ============================================================

@admin.register(CrossCuttingCommitment)
class CrossCuttingCommitmentAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "ordering",
        "is_published",
    )

    list_filter = (
        "is_published",
    )

    search_fields = (
        "title",
        "standard",
    )

    ordering = (
        "ordering",
        "title",
    )

    fieldsets = (
        (
            "Commitment",
            {
                "fields": (
                    "title",
                    "standard",
                    "icon",
                )
            },
        ),
        (
            "Publishing",
            {
                "fields": (
                    "ordering",
                    "is_published",
                )
            },
        ),
    )


# ============================================================
# 9. IMPACT METRIC ADMIN
# ============================================================

@admin.register(ImpactMetric)
class ImpactMetricAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "value",
        "unit",
        "priority",
        "reporting_period",
        "is_published",
        "ordering",
    )

    list_filter = (
        "is_published",
         "priority",
        "reporting_period",
    )

    search_fields = (
        "title",
        "description",
        "source_note",
        "reporting_period",
    )

    list_editable = (
        "priority",
        "is_published",
        "ordering",
    )

    ordering = (
        "ordering",
        "title",
    )
