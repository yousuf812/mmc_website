from django.db import models
from django.utils.text import slugify
from django.core.validators import FileExtensionValidator


class EngagementPage(models.Model):

    PAGE_TYPE_CHOICES = [
        ("volunteer", "Volunteer"),
        ("careers", "Work with us"),
        ("partnerships", "Partner with us"),
        ("donate", "Fund us"),
        ("suppliers", "Supply for us"),
    ]

    page_type = models.CharField(
        max_length=30,
        choices=PAGE_TYPE_CHOICES,
        unique=True
    )

    title = models.CharField(
        max_length=200
    )

    slug = models.SlugField(
        max_length=220,
        unique=True,
        blank=True
    )

    short_description = models.TextField(
        blank=True
    )

    content = models.TextField(
        blank=True
    )

    why_engage = models.TextField(
        blank=True,
        help_text="Explain why someone should engage with MMC through this section."
    )

    process = models.TextField(
        blank=True,
        help_text="Explain the engagement/application process."
    )

    requirements = models.TextField(
        blank=True,
        help_text="Relevant requirements or information needed from the visitor."
    )

    call_to_action = models.CharField(
        max_length=150,
        blank=True
    )

    call_to_action_url = models.URLField(
        blank=True
    )

    featured_image = models.ImageField(
        upload_to="engagement/",
        blank=True,
        null=True
    )

    image_alt_text = models.CharField(
        max_length=250,
        blank=True
    )

    is_published = models.BooleanField(
        default=True
    )

    ordering = models.PositiveIntegerField(
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = [
            "ordering",
            "title",
        ]
        verbose_name = "Engagement Page"
        verbose_name_plural = "Engagement Pages"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class VolunteerOpportunity(models.Model):
    OPPORTUNITY_TYPES = [
        ("volunteer", "Volunteer"),
        ("internship", "Internship"),
        ("staff", "Staff / Career"),
        ("consultant", "Consultant"),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    
    opportunity_type = models.CharField(
        max_length=30, 
        choices=OPPORTUNITY_TYPES, 
        default="volunteer"
    )
    area = models.CharField(
        max_length=150, 
        blank=True, 
        help_text="e.g. Field support, Skills & livelihood, Communications"
    )
    location = models.CharField(
        max_length=150, 
        blank=True, 
        help_text="e.g. Baidoa, Mogadishu, Remote"
    )
    commitment = models.CharField(
        max_length=150, 
        blank=True, 
        help_text="e.g. Part-time, 3 months / Flexible, 5 hrs/week"
    )
    
    description = models.TextField()
    responsibilities = models.TextField(blank=True)
    requirements = models.TextField(blank=True)
    application_instructions = models.TextField(blank=True)
    application_email = models.EmailField(blank=True)
    application_url = models.URLField(blank=True)
    deadline = models.DateField(blank=True, null=True)

    # টেবিলের View/Download ফিচারের জন্য এই ফিল্ডটি এখানে যোগ করা হয়েছে
    document = models.FileField(
        upload_to="engagement/opportunities/documents/",
        blank=True,
        null=True,
        verbose_name="Opportunity Document",
        help_text="Upload one PDF or other supporting document."
    )

    is_open = models.BooleanField(default=True)
    ordering = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["ordering", "-created_at"]
        verbose_name = "Opportunity"
        verbose_name_plural = "Opportunities"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} ({self.get_opportunity_type_display()})"



class JobVacancy(models.Model):

    TYPE_CHOICES = [
        ("jobs", "Jobs"),
        ("internships", "Internships"),
        ("consulting", "Consulting"),
        ("volunteer", "Volunteer"),
    ]

    LOCATION_CHOICES = [
        ("Mogadishu", "Mogadishu"),
        ("Baidoa", "Baidoa"),
        ("Remote", "Remote"),
        ("Somalia", "Somalia"),
        ("International", "International"),
    ]

    FUNCTIONAL_AREA_CHOICES = [
        ("programmes_field_operations", "Programmes & Field Operations"),
        ("technical_sectors_service_delivery", "Technical Sectors & Service Delivery"),
        ("protection_safeguarding_inclusion", "Protection, Safeguarding & Inclusion"),
        ("meal", "MEAL"),
        ("research_data_analytics", "Research & Data Analytics"),
        ("advocacy_policy_communications", "Advocacy, Policy & Communications"),
        ("fundraising_partnerships_donor_relations", "Fundraising, Partnerships & Donor Relations"),
        ("finance_accounting_audit", "Finance, Accounting & Audit"),
        ("human_resources_administration", "Human Resources & Administration"),
        ("logistics_procurement_supply_chain", "Logistics, Procurement & Supply Chain"),
        ("technology_it_digital_innovation", "Technology, IT & Digital Innovation"),
        ("governance_risk_compliance_security", "Governance, Risk, Compliance & Security"),
        ("engineering_infrastructure_environment", "Engineering, Infrastructure & Environment"),
    ]

    STATUS_CHOICES = [
        ("new", "New"),
        ("open", "Open"),
        ("closing_soon", "Closing Soon"),
        ("deadline_extended", "Deadline Extended"),
        ("readvertised", "Re-advertised"),
        ("closed", "Closed"),
        ("cancelled", "Cancelled"),
        ("filled", "Filled"),
    ]

    title = models.CharField(max_length=200)

    slug = models.SlugField(
        max_length=220,
        unique=True,
        blank=True
    )

    # Keep old field temporarily for existing data compatibility
    department = models.CharField(
        max_length=150,
        blank=True
    )

    location = models.CharField(
        max_length=150,
        choices=LOCATION_CHOICES,
        blank=True
    )

    employment_type = models.CharField(
        max_length=100,
        choices=TYPE_CHOICES,
        blank=True
    )

    functional_area = models.CharField(
        max_length=100,
        choices=FUNCTIONAL_AREA_CHOICES,
        blank=True
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default="open"
    )

    description = models.TextField()

    responsibilities = models.TextField(blank=True)

    qualifications = models.TextField(blank=True)

    experience = models.TextField(blank=True)

    application_instructions = models.TextField(blank=True)

    application_email = models.EmailField(blank=True)

    application_url = models.URLField(blank=True)

    closing_date = models.DateField(
        blank=True,
        null=True
    )

    # Keep temporarily for compatibility with existing code
    is_open = models.BooleanField(default=True)

    ordering = models.PositiveIntegerField(default=0)

    circular_document = models.FileField(
        upload_to="job_circulars/%Y/%m/",
        blank=True,
        null=True,
        help_text="Upload official circular (PDF, DOC, DOCX, PNG, JPG)",
        validators=[
            FileExtensionValidator(
                allowed_extensions=["pdf", "doc", "docx", "jpg", "jpeg", "png"]
            )
        ]
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["ordering", "-created_at"]
        verbose_name = "Job Vacancy"
        verbose_name_plural = "Job Vacancies"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        # Keep legacy is_open field synchronized with the new status
        self.is_open = self.status not in ["closed", "cancelled", "filled"]

        super().save(*args, **kwargs)

    @property
    def can_apply(self):
        return self.status not in ["closed", "cancelled", "filled"]

    def __str__(self):
        return self.title


class JobApplication(models.Model):

    class ApplicationStatus(models.TextChoices):
        RECEIVED = "received", "Received"
        UNDER_REVIEW = "under_review", "Under Review"
        SHORTLISTED = "shortlisted", "Shortlisted"
        REJECTED = "rejected", "Rejected"
        HIRED = "hired", "Hired"

    vacancy = models.ForeignKey(
        JobVacancy,
        on_delete=models.PROTECT,
        related_name="applications",
    )

    full_name = models.CharField(
        max_length=200,
    )

    email = models.EmailField()

    phone = models.CharField(
        max_length=30,
    )

    area_of_expertise = models.CharField(
        max_length=255,
    )

    sector = models.CharField(
        max_length=150,
    )

    language = models.CharField(
        max_length=255,
        help_text="Languages you speak, e.g. English, Somali.",
    )

    availability = models.CharField(
        max_length=150,
        help_text="e.g. Full-time, Part-time, Immediate, or 2 weeks.",
    )

    cv_or_sample_work = models.FileField(
        upload_to="engagement/job_applications/",
    )

    daily_rate_expectation = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        help_text="Optional daily rate expectation.",
    )

    status = models.CharField(
        max_length=20,
        choices=ApplicationStatus.choices,
        default=ApplicationStatus.RECEIVED,
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["-submitted_at"]
        verbose_name = "Job Application"
        verbose_name_plural = "Job Applications"

    def __str__(self):
        return f"{self.full_name} — {self.vacancy.title}"


class VolunteerApplication(models.Model):

    class ApplicationStatus(models.TextChoices):
        RECEIVED = "received", "Received"
        UNDER_REVIEW = "under_review", "Under Review"
        SHORTLISTED = "shortlisted", "Shortlisted"
        ACCEPTED = "accepted", "Accepted"
        REJECTED = "rejected", "Rejected"

    opportunity = models.ForeignKey(
        VolunteerOpportunity,
        on_delete=models.PROTECT,
        related_name="applications",
    )

    full_name = models.CharField(max_length=200)

    email = models.EmailField()

    phone = models.CharField(max_length=30)

    location = models.CharField(
        max_length=200,
        blank=True,
    )

    skills_and_experience = models.TextField(
        help_text="Describe your relevant skills and experience.",
    )

    motivation = models.TextField(
        help_text="Why would you like to volunteer with MMC?",
    )

    availability = models.CharField(
        max_length=200,
        help_text="e.g. Weekends, weekdays, or specific hours.",
    )

    cv_or_supporting_document = models.FileField(
        upload_to="engagement/volunteer_applications/",
        blank=True,
        null=True,
    )

    status = models.CharField(
        max_length=20,
        choices=ApplicationStatus.choices,
        default=ApplicationStatus.RECEIVED,
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["-submitted_at"]
        verbose_name = "Volunteer Application"
        verbose_name_plural = "Volunteer Applications"

    def __str__(self):
        return f"{self.full_name} — {self.opportunity.title}"





class MMCTestimonial(models.Model):

    # --------------------------------------------------
    # STEP 1: AUDIENCE
    # --------------------------------------------------

    AUDIENCE_CHOICES = [
        ("employee", "Employee"),
        ("supplier", "Supplier or service provider"),
        ("partner", "Partner or client"),
        ("donor", "Donor or funder"),
    ]

    SPEAKING_AS_CHOICES = [
        ("individual", "An individual"),
        ("organisation", "An organisation / entity"),
    ]

    audience = models.CharField(
        max_length=30,
        choices=AUDIENCE_CHOICES,
        default="employee",
    )

    speaking_as = models.CharField(
        max_length=20,
        choices=SPEAKING_AS_CHOICES,
        default="individual",
    )

    # --------------------------------------------------
    # STEP 2: ABOUT YOU
    # --------------------------------------------------

    SHOW_NAME_CHOICES = [
        ("full_name", "Full name"),
        ("first_name", "First name only"),
        ("initials", "Initials"),
        ("anonymous", "Anonymous"),
    ]

    name = models.CharField(
        max_length=150,
        verbose_name="Full name",
    )

    show_name_as = models.CharField(
        max_length=20,
        choices=SHOW_NAME_CHOICES,
        default="full_name",
    )

    role = models.CharField(
        max_length=150,
        blank=True,
    )

    organisation_name = models.CharField(
        max_length=200,
        blank=True,
    )

    organisation_type = models.CharField(
        max_length=150,
        blank=True,
        help_text="Organisation or entity type.",
    )

    location = models.CharField(
        max_length=150,
        blank=True,
    )

    photo = models.ImageField(
        upload_to="testimonials/",
        blank=True,
        null=True,
        help_text="Optional photo or organisation logo. Upload only with permission.",
    )

    # --------------------------------------------------
    # STEP 3: AUDIENCE-SPECIFIC EXPERIENCE
    # --------------------------------------------------

    EMPLOYEE_RELATIONSHIP_CHOICES = [
        ("current", "Current employee"),
        ("former", "Former employee"),
    ]

    SUPPLIER_SERVICE_CHOICES = [
        ("goods", "Goods"),
        ("works", "Works"),
        ("services", "Services"),
        ("consultancy", "Consultancy"),
    ]

    PARTNER_ENGAGEMENT_CHOICES = [
        ("implementing_partner", "Implementing partner"),
        ("advisory", "Advisory and technical assistance"),
        ("advocacy", "Advocacy partner"),
        ("consortium", "Consortium partnership"),
    ]

    DONOR_SUPPORT_CHOICES = [
        ("grant", "Grant"),
        ("contract", "Contract"),
        ("in_kind", "In-kind"),
        ("individual_giving", "Individual giving"),
    ]

    employee_relationship = models.CharField(
        max_length=20,
        choices=EMPLOYEE_RELATIONSHIP_CHOICES,
        blank=True,
    )

    supplier_services = models.JSONField(
        default=list,
        blank=True,
    )

    partner_engagement = models.JSONField(
        default=list,
        blank=True,
    )

    donor_support = models.JSONField(
        default=list,
        blank=True,
    )

    period = models.CharField(
        max_length=100,
        blank=True,
        default="",
        help_text="Example: 2021 to 2024.",
    )

    project = models.CharField(
        max_length=200,
        blank=True,
    )

    quote = models.TextField(
        help_text="Write your testimonial in up to 300 words.",
    )

    # --------------------------------------------------
    # STEP 4: CONSENT
    # --------------------------------------------------

    consent_confirmed = models.BooleanField(
        default=False,
    )

    organisation_authorised = models.BooleanField(
        default=False,
    )

    # --------------------------------------------------
    # MMC ADMIN PUBLISHING
    # --------------------------------------------------

    excerpt = models.CharField(
        max_length=300,
        blank=True,
        help_text="Short testimonial excerpt for cards. Maximum 300 characters.",
    )

    originally_published_date = models.DateField(
        blank=True,
        null=True,
    )

    posted_date = models.DateField(
        blank=True,
        null=True,
    )

    is_featured = models.BooleanField(
        default=False,
    )

    is_published = models.BooleanField(
        default=False,
    )

    SHOW_ON_CHOICES = [
        ("get_involved", "Get involved"),
        ("work_for_us", "Work for us"),
        ("supply_for_us", "Supply for us"),
        ("partner_with_us", "Partner with us"),
        ("fund_us", "Fund us"),
    ]

    show_on = models.JSONField(
        default=list,
        blank=True,
    )

    # --------------------------------------------------
    # EXISTING FIELDS: KEEP FOR COMPATIBILITY
    # --------------------------------------------------

    ordering = models.PositiveIntegerField(
        default=0,
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="Legacy active status",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        verbose_name = "MMC Testimonial"
        verbose_name_plural = "Voices of MMC"
        ordering = ["ordering", "-created_at"]

    def __str__(self):
        return self.name


# ============================================================
# PARTNER WITH US PAGE - NEW CMS MODELS
# ============================================================

class PartnerWithUsPage(models.Model):
    """
    Main CMS settings for the Partner With Us page.
    Only one published page is intended.
    """

    title = models.CharField(
        max_length=200,
        default="Partner with us for lasting change"
    )

    short_statement = models.TextField(
        help_text="Short introduction displayed in the hero section."
    )

    hero_image = models.ImageField(
        upload_to="partnerships/hero/",
        blank=True,
        null=True
    )

    hero_image_alt = models.CharField(
        max_length=250,
        blank=True
    )

    hero_image_caption = models.CharField(
        max_length=250,
        blank=True
    )

    hero_image_credit = models.CharField(
        max_length=250,
        blank=True
    )

    # WhatsApp settings
    whatsapp_number = models.CharField(
        max_length=30,
        blank=True,
        help_text="Include country code, e.g. 252XXXXXXXXX"
    )

    whatsapp_message = models.CharField(
        max_length=500,
        default="Hello MMC, I would like to ask about partnering with MMC."
    )

    whatsapp_response_time = models.CharField(
        max_length=200,
        blank=True,
        help_text="Example: We reply within one working day."
    )

    whatsapp_notice = models.CharField(
        max_length=300,
        default="Please do not share sensitive personal information in chat."
    )

    # Publishing
    is_published = models.BooleanField(default=True)

    updated_at = models.DateTimeField(auto_now=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Partner With Us Page"
        verbose_name_plural = "Partner With Us Page"

    def __str__(self):
        return self.title


class PartnerWithUsProofPoint(models.Model):
    """
    Editable Why MMC proof points.
    Buyer requires 3 to 4 proof points.
    """

    page = models.ForeignKey(
        PartnerWithUsPage,
        on_delete=models.CASCADE,
        related_name="proof_points"
    )

    heading = models.CharField(max_length=150)

    description = models.TextField(
        help_text="A short supporting statement."
    )

    ordering = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["ordering", "id"]
        verbose_name = "Why MMC Proof Point"
        verbose_name_plural = "Why MMC Proof Points"

    def __str__(self):
        return self.heading


class PartnerWithUsOrganisation(models.Model):
    """
    Organisations that have trusted MMC.
    """

    ORGANISATION_TYPES = [
        ("client", "Client"),
        ("implementing_partner", "Implementing Partner"),
        ("advisory_partner", "Advisory / Technical Assistance Partner"),
        ("advocacy_partner", "Advocacy Partner"),
        ("consortium_partner", "Consortium Partner"),
        ("other", "Other"),
    ]

    page = models.ForeignKey(
        PartnerWithUsPage,
        on_delete=models.CASCADE,
        related_name="organisations"
    )

    name = models.CharField(max_length=200)

    organisation_type = models.CharField(
        max_length=40,
        choices=ORGANISATION_TYPES,
        default="other"
    )

    logo = models.ImageField(
        upload_to="partnerships/organisations/"
    )

    logo_alt_text = models.CharField(max_length=250)

    website = models.URLField(blank=True)

    permission_confirmed = models.BooleanField(
        default=False,
        help_text="Confirm that permission to display this logo has been obtained."
    )

    ordering = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["ordering", "name"]
        verbose_name = "Trusted Organisation"
        verbose_name_plural = "Trusted Organisations"

    def __str__(self):
        return self.name


class PartnerWithUsVoice(models.Model):
    """
    Testimonials from partners and clients.
    """

    SPEAKER_TYPES = [
        ("partner", "Partner"),
        ("client", "Client"),
    ]

    PUBLICATION_STATUS = [
        ("draft", "Draft"),
        ("review", "Under Review"),
        ("ready", "Ready for publishing"),
        ("rejected", "Rejected"),
    ]

    page = models.ForeignKey(
        PartnerWithUsPage,
        on_delete=models.CASCADE,
        related_name="voices"
    )

    speaker_type = models.CharField(
        max_length=20,
        choices=SPEAKER_TYPES
    )

    quote = models.TextField()

    speaker_name = models.CharField(max_length=150)

    speaker_role = models.CharField(max_length=150)

    organisation_name = models.CharField(max_length=200)

    speaker_photo = models.ImageField(
        upload_to="partnerships/voices/",
        blank=True,
        null=True
    )

    organisation_logo = models.ImageField(
        upload_to="partnerships/voices/logos/",
        blank=True,
        null=True
    )

    publication_status = models.CharField(
        max_length=20,
        choices=PUBLICATION_STATUS,
        default="draft"
    )

    show_on_partner_page = models.BooleanField(default=False)

    consent_confirmed = models.BooleanField(default=False)

    ordering = models.PositiveIntegerField(default=0)

    submitted_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["ordering", "-submitted_at"]
        verbose_name = "Partner / Client Voice"
        verbose_name_plural = "Partner / Client Voices"

    def __str__(self):
        return f"{self.speaker_name} - {self.organisation_name}"


class PartnershipEnquiry(models.Model):
    """
    Partnership enquiry submissions from the website.
    """

    ORGANISATION_TYPE_CHOICES = [
        ("ngo", "NGO"),
        ("un_agency", "UN agency"),
        ("government", "Government or local authority"),
        ("donor", "Donor"),
        ("private_sector", "Private sector"),
        ("university", "University or research body"),
        ("other", "Other"),
    ]

    ENGAGEMENT_CHOICES = [
        ("implementing_partner", "Implementing partner"),
        ("advisory_assistance", "Advisory and technical assistance"),
        ("advocacy_partner", "Advocacy partner"),
        ("consortium", "Consortium partnership"),
    ]

    HEAR_ABOUT_CHOICES = [
        ("website", "MMC Website"),
        ("referral", "Referral"),
        ("social_media", "Social Media"),
        ("event", "Event"),
        ("existing_partner", "Existing Partner"),
        ("other", "Other"),
    ]

    STATUS_CHOICES = [
        ("new", "New"),
        ("reviewing", "Under Review"),
        ("contacted", "Contacted"),
        ("in_discussion", "In Discussion"),
        ("accepted", "Accepted"),
        ("declined", "Declined"),
        ("closed", "Closed"),
    ]

    organisation_name = models.CharField(max_length=250)

    organisation_type = models.CharField(
        max_length=30,
        choices=ORGANISATION_TYPE_CHOICES
    )

    contact_person = models.CharField(max_length=200)

    role = models.CharField(max_length=150, blank=True)

    email = models.EmailField()

    phone = models.CharField(max_length=40, blank=True)

    # Stores multiple selected engagement types.
    engagement_types = models.JSONField(
        default=list,
        help_text="Selected partnership engagement types."
    )

    country_or_district = models.CharField(
        max_length=200,
        blank=True
    )

    expected_timeline = models.CharField(
        max_length=200,
        blank=True
    )

    message = models.TextField()

    how_did_you_hear = models.CharField(
        max_length=30,
        choices=HEAR_ABOUT_CHOICES,
        blank=True
    )

    safeguarding_acknowledged = models.BooleanField(
        default=False
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="new"
    )

    admin_notes = models.TextField(blank=True)

    submitted_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-submitted_at"]
        verbose_name = "Partnership Enquiry"
        verbose_name_plural = "Partnership Enquiries"

    def __str__(self):
        return f"{self.organisation_name} - {self.contact_person}"

