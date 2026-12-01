from django.contrib import admin


from .models import (
    EngagementPage,
    VolunteerOpportunity,
    JobVacancy,
    JobApplication,
    VolunteerApplication
)
from .models import MMCTestimonial
from .models import (
    PartnerWithUsPage,
    PartnerWithUsProofPoint,
    PartnerWithUsOrganisation,
    PartnerWithUsVoice,
    PartnershipEnquiry,
)




@admin.register(EngagementPage)
class EngagementPageAdmin(admin.ModelAdmin):

    list_display = [
        "title",
        "page_type",
        "is_published",
        "ordering",
        "updated_at",
    ]

    list_filter = [
        "page_type",
        "is_published",
    ]

    search_fields = [
        "title",
        "short_description",
        "content",
        "why_engage",
    ]

    prepopulated_fields = {
        "slug": ("title",)
    }

    ordering = [
        "ordering",
        "title",
    ]

    fieldsets = (
        (
            "Page Information",
            {
                "fields": (
                    "page_type",
                    "title",
                    "slug",
                    "short_description",
                    "content",
                )
            },
        ),
        (
            "Engagement Details",
            {
                "fields": (
                    "why_engage",
                    "process",
                    "requirements",
                )
            },
        ),
        (
            "Call To Action",
            {
                "fields": (
                    "call_to_action",
                    "call_to_action_url",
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
                    "is_published",
                    "ordering",
                )
            },
        ),
    )



@admin.register(VolunteerOpportunity)
class VolunteerOpportunityAdmin(admin.ModelAdmin):
    list_display = [
        "title",
        "opportunity_type",
        "area",
        "location",
        "commitment",
        "deadline",
        "has_document",
        "is_open",
        "ordering",
    ]

    list_filter = [
        "opportunity_type",
        "is_open",
        "area",
        "location",
        "deadline",
    ]

    search_fields = [
        "title",
        "area",
        "location",
        "description",
        "requirements",
    ]

    prepopulated_fields = {"slug": ("title",)}
    ordering = ["ordering", "title"]

    fieldsets = (
        ("Opportunity Information", {
            "fields": (
                "title",
                "slug",
                "opportunity_type",
                "area",
                "location",
                "commitment",
                "description",
            )
        }),
        ("Role Details", {
            "fields": (
                "responsibilities",
                "requirements",
            )
        }),
        ("Application", {
            "fields": (
                "application_instructions",
                "application_email",
                "application_url",
                "deadline",
            )
        }),
        ("Supporting Document", {
            "fields": (
                "document",
            )
        }),
        ("Status & Ordering", {
            "fields": (
                "is_open",
                "ordering",
            )
        }),
    )

    @admin.display(boolean=True, description="Document Attached")
    def has_document(self, obj):
        return bool(obj.document)





@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):

    list_display = [
        "full_name",
        "vacancy",
        "email",
        "phone",
        "sector",
        "status",
        "submitted_at",
    ]

    list_filter = [
        "status",
        "sector",
        "availability",
        "submitted_at",
    ]

    search_fields = [
        "full_name",
        "email",
        "phone",
        "area_of_expertise",
        "sector",
        "vacancy__title",
    ]

    readonly_fields = [
        "submitted_at",
        "updated_at",
    ]

    list_editable = [
        "status",
    ]

    list_select_related = [
        "vacancy",
    ]

    date_hierarchy = "submitted_at"
    ordering = ["-submitted_at"]
    list_per_page = 25

    fieldsets = (
        (
            "Job Information",
            {
                "fields": (
                    "vacancy",
                ),
            },
        ),
        (
            "Applicant Information",
            {
                "fields": (
                    "full_name",
                    "email",
                    "phone",
                    "area_of_expertise",
                    "sector",
                    "language",
                    "availability",
                    "daily_rate_expectation",
                ),
            },
        ),
        (
            "CV / Sample Work",
            {
                "fields": (
                    "cv_or_sample_work",
                ),
            },
        ),
        (
            "Application Review",
            {
                "fields": (
                    "status",
                    "submitted_at",
                    "updated_at",
                ),
            },
        ),
    )




@admin.register(VolunteerApplication)
class VolunteerApplicationAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "opportunity",
        "email",
        "phone",
        "status",
        "submitted_at",
    )

    list_filter = (
        "status",
        "opportunity",
        "submitted_at",
    )

    search_fields = (
        "full_name",
        "email",
        "phone",
        "opportunity__title",
    )

    readonly_fields = (
        "submitted_at",
        "updated_at",
    )

    list_per_page = 25

    fieldsets = (
        (
            "Applicant Information",
            {
                "fields": (
                    "opportunity",
                    "full_name",
                    "email",
                    "phone",
                    "location",
                ),
            },
        ),
        (
            "Volunteer Details",
            {
                "fields": (
                    "skills_and_experience",
                    "motivation",
                    "availability",
                    "cv_or_supporting_document",
                ),
            },
        ),
        (
            "Application Review",
            {
                "fields": (
                    "status",
                    "submitted_at",
                    "updated_at",
                ),
            },
        ),
    )
    




@admin.register(JobVacancy)
class JobVacancyAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "employment_type",
        "location",
        "functional_area",
        "closing_date",
        "status",
        "is_open",
    )

    list_filter = (
        "employment_type",
        "location",
        "functional_area",
        "status",
    )

    search_fields = (
        "title",
        "description",
    )

    prepopulated_fields = {
        "slug": ("title",),
    }

    ordering = (
        "ordering",
        "-created_at",
    )

    list_editable = (
        "status",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (
        ("Opportunity Information", {
            "fields": (
                "title",
                "slug",
                "employment_type",
                "location",
                "functional_area",
            )
        }),

        ("Opportunity Details", {
            "fields": (
                "description",
                "responsibilities",
                "qualifications",
                "experience",
            )
        }),

        ("Application Information", {
            "fields": (
                "application_instructions",
                "application_email",
                "application_url",
                "closing_date",
                "circular_document",
            )
        }),

        ("Publication Status", {
            "fields": (
                "status",
                "is_open",
                "ordering",
            )
        }),

        ("System Information", {
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )


@admin.register(MMCTestimonial)
class MMCTestimonialAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "role",
        "location",
        "ordering",
        "is_active",
    )

    list_editable = (
        "ordering",
        "is_active",
    )

    search_fields = (
        "name",
        "role",
        "location",
        "quote",
    )

    list_filter = (
        "is_active",
        "location",
    )

    ordering = ("ordering", "-created_at")



# ============================================================
# PARTNER WITH US - ADMIN CONFIGURATION
# ============================================================


class PartnerWithUsProofPointInline(admin.TabularInline):

    model = PartnerWithUsProofPoint

    extra = 1

    fields = (
        "heading",
        "description",
        "ordering",
        "is_active",
    )

    ordering = ("ordering",)


class PartnerWithUsOrganisationInline(admin.TabularInline):

    model = PartnerWithUsOrganisation

    extra = 1

    fields = (
        "name",
        "organisation_type",
        "logo",
        "logo_alt_text",
        "website",
        "permission_confirmed",
        "ordering",
        "is_active",
    )

    ordering = ("ordering",)

    show_change_link = True


class PartnerWithUsVoiceInline(admin.TabularInline):

    model = PartnerWithUsVoice

    extra = 0

    fields = (
        "speaker_type",
        "speaker_name",
        "organisation_name",
        "publication_status",
        "show_on_partner_page",
        "consent_confirmed",
        "ordering",
    )

    ordering = ("ordering",)

    show_change_link = True


@admin.register(PartnerWithUsPage)
class PartnerWithUsPageAdmin(admin.ModelAdmin):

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
        "short_statement",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    inlines = (
        PartnerWithUsProofPointInline,
        PartnerWithUsOrganisationInline,
        PartnerWithUsVoiceInline,
    )

    fieldsets = (

        (
            "Hero Section",
            {
                "fields": (
                    "title",
                    "short_statement",
                    "hero_image",
                    "hero_image_alt",
                    "hero_image_caption",
                    "hero_image_credit",
                )
            },
        ),

        (
            "WhatsApp Settings",
            {
                "fields": (
                    "whatsapp_number",
                    "whatsapp_message",
                    "whatsapp_response_time",
                    "whatsapp_notice",
                )
            },
        ),

        (
            "Publishing",
            {
                "fields": (
                    "is_published",
                )
            },
        ),

        (
            "System Information",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                ),
                "classes": ("collapse",),
            },
        ),

    )

    def has_add_permission(self, request):
        # Keep only one main Partner With Us page.
        return not PartnerWithUsPage.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


# ============================================================
# PARTNER WITH US - TRUSTED ORGANISATIONS
# ============================================================

@admin.register(PartnerWithUsOrganisation)
class PartnerWithUsOrganisationAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "organisation_type",
        "permission_confirmed",
        "is_active",
        "ordering",
    )

    list_filter = (
        "organisation_type",
        "permission_confirmed",
        "is_active",
    )

    search_fields = (
        "name",
    )

    list_editable = (
        "permission_confirmed",
        "is_active",
        "ordering",
    )

    ordering = (
        "ordering",
        "name",
    )


# ============================================================
# PARTNER WITH US - VOICES / TESTIMONIALS
# ============================================================

@admin.register(PartnerWithUsVoice)
class PartnerWithUsVoiceAdmin(admin.ModelAdmin):

    list_display = (
        "speaker_name",
        "speaker_type",
        "organisation_name",
        "publication_status",
        "show_on_partner_page",
        "consent_confirmed",
        "ordering",
    )

    list_filter = (
        "speaker_type",
        "publication_status",
        "show_on_partner_page",
        "consent_confirmed",
    )

    search_fields = (
        "speaker_name",
        "organisation_name",
        "speaker_role",
        "quote",
    )

    list_editable = (
        "publication_status",
        "show_on_partner_page",
        "consent_confirmed",
        "ordering",
    )

    readonly_fields = (
        "submitted_at",
        "updated_at",
    )

    ordering = (
        "ordering",
        "-submitted_at",
    )

    fieldsets = (

        (
            "Speaker Information",
            {
                "fields": (
                    "page",
                    "speaker_type",
                    "speaker_name",
                    "speaker_role",
                    "organisation_name",
                )
            },
        ),

        (
            "Testimonial",
            {
                "fields": (
                    "quote",
                    "speaker_photo",
                    "organisation_logo",
                )
            },
        ),

        (
            "Publishing & Consent",
            {
                "fields": (
                    "publication_status",
                    "show_on_partner_page",
                    "consent_confirmed",
                    "ordering",
                )
            },
        ),

        (
            "System Information",
            {
                "fields": (
                    "submitted_at",
                    "updated_at",
                ),
                "classes": ("collapse",),
            },
        ),

    )


# ============================================================
# PARTNERSHIP ENQUIRY - ADMIN
# ============================================================

@admin.register(PartnershipEnquiry)
class PartnershipEnquiryAdmin(admin.ModelAdmin):

    list_display = (
        "organisation_name",
        "organisation_type",
        "contact_person",
        "email",
        "status",
        "submitted_at",
    )

    list_filter = (
        "organisation_type",
        "status",
        "how_did_you_hear",
        "safeguarding_acknowledged",
        "submitted_at",
    )

    search_fields = (
        "organisation_name",
        "contact_person",
        "email",
        "phone",
        "country_or_district",
    )

    list_editable = (
        "status",
    )

    readonly_fields = (
        "submitted_at",
        "updated_at",
    )

    date_hierarchy = "submitted_at"

    ordering = (
        "-submitted_at",
    )

    list_per_page = 25

    fieldsets = (

        (
            "Organisation Information",
            {
                "fields": (
                    "organisation_name",
                    "organisation_type",
                )
            },
        ),

        (
            "Contact Information",
            {
                "fields": (
                    "contact_person",
                    "role",
                    "email",
                    "phone",
                )
            },
        ),

        (
            "Partnership Requirements",
            {
                "fields": (
                    "engagement_types",
                    "country_or_district",
                    "expected_timeline",
                    "message",
                    "how_did_you_hear",
                )
            },
        ),

        (
            "Safeguarding",
            {
                "fields": (
                    "safeguarding_acknowledged",
                )
            },
        ),

        (
            "Review & Management",
            {
                "fields": (
                    "status",
                    "admin_notes",
                    "submitted_at",
                    "updated_at",
                )
            },
        ),

    )

