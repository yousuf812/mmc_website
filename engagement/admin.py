
from django import forms
from django.contrib import admin, messages
from django.contrib.admin import ModelAdmin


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


class TestimonialShowOnFilter(admin.SimpleListFilter):
    title = "Display page"
    parameter_name = "show_on"

    def lookups(self, request, model_admin):
        return MMCTestimonial.SHOW_ON_CHOICES

    def queryset(self, request, queryset):
        value = self.value()

        if value:
            return queryset.filter(show_on__contains=[value])

        return queryset




# ==========================================================
# VOICES OF MMC - CUSTOM ADMIN FORM
# ==========================================================


class MMCTestimonialAdminForm(forms.ModelForm):

    supplier_services = forms.MultipleChoiceField(
        choices=MMCTestimonial.SUPPLIER_SERVICE_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    partner_engagement = forms.MultipleChoiceField(
        choices=MMCTestimonial.PARTNER_ENGAGEMENT_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    donor_support = forms.MultipleChoiceField(
        choices=MMCTestimonial.DONOR_SUPPORT_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    show_on = forms.MultipleChoiceField(
        choices=MMCTestimonial.SHOW_ON_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    class Meta:
        model = MMCTestimonial
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.pk:
            self.initial["supplier_services"] = self.instance.supplier_services or []
            self.initial["partner_engagement"] = self.instance.partner_engagement or []
            self.initial["donor_support"] = self.instance.donor_support or []
            self.initial["show_on"] = self.instance.show_on or []

    def clean(self):
        cleaned_data = super().clean()

        audience = cleaned_data.get("audience")
        speaking_as = cleaned_data.get("speaking_as")

        # Employees always speak as individuals.
        if audience == "employee":
            cleaned_data["speaking_as"] = "individual"
            speaking_as = "individual"

        # Audience-specific required fields.
        if audience == "employee":
            if not cleaned_data.get("employee_relationship"):
                self.add_error(
                    "employee_relationship",
                    "Please select your relationship with MMC."
                )

        elif audience == "supplier":
            if not cleaned_data.get("supplier_services"):
                self.add_error(
                    "supplier_services",
                    "Please select at least one supplier service."
                )

        elif audience == "partner":
            if not cleaned_data.get("partner_engagement"):
                self.add_error(
                    "partner_engagement",
                    "Please select at least one engagement type."
                )

        elif audience == "donor":
            if not cleaned_data.get("donor_support"):
                self.add_error(
                    "donor_support",
                    "Please select at least one support type."
                )

        # Period is required for everyone.
        if not cleaned_data.get("period"):
            self.add_error(
                "period",
                "Please enter the period of your experience with MMC."
            )

        # Organisation-specific validation.
        if speaking_as == "organisation":

            if not cleaned_data.get("organisation_name"):
                self.add_error(
                    "organisation_name",
                    "Organisation name is required."
                )

            if not cleaned_data.get("organisation_type"):
                self.add_error(
                    "organisation_type",
                    "Organisation type is required."
                )

            if not cleaned_data.get("organisation_authorised"):
                self.add_error(
                    "organisation_authorised",
                    "Organisation authorisation is required."
                )

        # Maximum 300 words.
        quote = cleaned_data.get("quote", "")

        if quote and len(quote.split()) > 300:
            self.add_error(
                "quote",
                "Your testimonial cannot exceed 300 words."
            )

        return cleaned_data



# ==========================================================
# VOICES OF MMC - ADMIN
# ==========================================================

@admin.register(MMCTestimonial)
class MMCTestimonialAdmin(admin.ModelAdmin):

    form = MMCTestimonialAdminForm

    list_display = (
        "name",
        "audience",
        "speaking_as",
        "location",
        "is_featured",
        "is_published",
        "ordering",
        "is_active",
    )

    list_display_links = (
        "name",
    )

    list_editable = (
        "is_featured",
        "ordering",
        "is_active",
    )

    search_fields = (
        "name",
        "organisation_name",
        "role",
        "location",
        "project",
        "quote",
    )

    list_filter = (
        "audience",
        "speaking_as",
        "is_published",
        "is_featured",
        "is_active",
        "consent_confirmed",
        "location",
        TestimonialShowOnFilter,
    )

    # date_hierarchy = "created_at"

    list_per_page = 25

    ordering = (
        "ordering",
        "-created_at",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (

    (
        "STEP 1 — AUDIENCE",
        {
            "fields": (
                "audience",
                "speaking_as",
            ),
        },
    ),

    (
        "STEP 2 — ABOUT YOU",
        {
            "fields": (
                "name",
                "show_name_as",
                "role",
                "organisation_name",
                "organisation_type",
                "location",
                "photo",
            ),
        },
    ),

    (
        "STEP 3 — EXPERIENCE",
        {
            "fields": (
                "employee_relationship",
                "supplier_services",
                "partner_engagement",
                "donor_support",
                "period",
                "project",
                "quote",
            ),
        },
    ),

    (
        "STEP 4 — CONSENT",
        {
            "fields": (
                "consent_confirmed",
                "organisation_authorised",
            ),
        },
    ),

    (
        "MMC PUBLISHING SETTINGS",
        {
            "fields": (
                "excerpt",
                "originally_published_date",
                "posted_date",
                "is_featured",
                "is_published",
                "show_on",
                "ordering",
                "is_active",
            ),
        },
    ),

    (
        "RECORD INFORMATION",
        {
            "fields": (
                "created_at",
                "updated_at",
            ),
            "classes": ("collapse",),
        },
    ),

    )

    # ------------------------------------------------------
    # BULK ACTIONS
    # ------------------------------------------------------

    actions = (
        "publish_testimonials",
        "unpublish_testimonials",
    )

    @admin.action(description="Publish selected testimonials")
    def publish_testimonials(self, request, queryset):

        eligible = queryset.filter(
            consent_confirmed=True,
        ).exclude(
            speaking_as="organisation",
            organisation_authorised=False,
        )

        eligible_count = eligible.count()
        rejected_count = queryset.count() - eligible_count

        eligible.update(is_published=True)

        if eligible_count:
            self.message_user(
                request,
                f"{eligible_count} testimonial(s) successfully published.",
                messages.SUCCESS,
            )

        if rejected_count:
            self.message_user(
                request,
                f"{rejected_count} testimonial(s) were not published "
                "because consent or organisation authorisation is missing.",
                messages.WARNING,
            )

    @admin.action(description="Unpublish selected testimonials")
    def unpublish_testimonials(self, request, queryset):

        updated = queryset.update(is_published=False)

        self.message_user(
            request,
            f"{updated} testimonial(s) unpublished.",
            messages.SUCCESS,
        )

    change_list_template = (
    "admin/engagement/mmctestimonial/change_list.html"
    )

def save_model(self, request, obj, form, change):

    if obj.is_published:

        if not obj.consent_confirmed:
            obj.is_published = False

            self.message_user(
                request,
                "Cannot publish: testimonial consent is required.",
                messages.ERROR,
            )

        elif (
            obj.speaking_as == "organisation"
            and not obj.organisation_authorised
        ):
            obj.is_published = False

            self.message_user(
                request,
                "Cannot publish: organisation authorisation is required.",
                messages.ERROR,
            )

    super().save_model(request, obj, form, change)


def changelist_view(self, request, extra_context=None):

    extra_context = extra_context or {}

    testimonials = MMCTestimonial.objects.all()

    extra_context.update({
        "pending_count": testimonials.filter(
            is_active=True,
            is_published=False
        ).count(),

        "published_count": testimonials.filter(
            is_published=True
        ).count(),

        "featured_count": testimonials.filter(
            is_featured=True,
            is_published=True,
        ).count(),
    })

    return super().changelist_view(
        request,
        extra_context=extra_context,
    )

class Media:
    
    js = (
            "admin/js/mmc_testimonial_admin.js",
        )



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

