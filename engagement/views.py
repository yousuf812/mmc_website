

from django.db.models import Q
from .models import (
    EngagementPage,
    VolunteerOpportunity,
    JobVacancy,
)
from .models import MMCTestimonial
from .forms import PublicMMCTestimonialForm
from django.contrib import messages
from pages.models import ImpactStatistic

from .forms import JobApplicationForm
from .models import VolunteerApplication
from .forms import VolunteerApplicationForm
import logging

from django.conf import settings
from django.core.mail import send_mail




from django.shortcuts import get_object_or_404, redirect, render

from .forms import PartnershipEnquiryForm
from .models import (
    EngagementPage,
    PartnerWithUsPage,
    PartnershipEnquiry,
)
logger = logging.getLogger(__name__)



# Shared submenu for all Get Involved pages
GET_INVOLVED_MENU = [
    {
        "title": "Work with us",
        "slug": "join-our-team",
    },
    {
    "title": "Fund us",
    "slug": "fund-us",
    },
    {
        "title": "Supply for us",
        "slug": "suppliers-contractors",
    },
    {
        "title": "Partner with us",
        "slug": "partnerships",
    },
]



def get_involved_home(request):
    pages = EngagementPage.objects.filter(
        is_published=True
    ).order_by("ordering", "title")

    opportunities = VolunteerOpportunity.objects.filter(
        is_open=True
    ).order_by("ordering", "title")[:3]

    vacancies = JobVacancy.objects.filter(
        is_open=True
    ).order_by("ordering", "title")[:3]

    context = {
        "pages": pages,
        "opportunities": opportunities,
        "vacancies": vacancies,
        "get_involved_menu": GET_INVOLVED_MENU,
        "active_engagement_slug": "",
        "testimonials": get_published_testimonials("get_involved"),
    }

    return render(
        request,
        "engagement/get_involved_home.html",
        context,
    )








def engagement_page(request, slug):

    # ==========================================
    # PARTNER WITH US PAGE
    # Uses the existing PartnerWithUsPage model
    # ==========================================

    if slug == "partnerships":

        partner_page = (
            PartnerWithUsPage.objects
            .filter(is_published=True)
            .prefetch_related(
                "proof_points",
                "organisations",
                "voices",
            )
            .first()
        )

        context = {
            "partner_page": partner_page,
            "menu": GET_INVOLVED_MENU,
            "get_involved_menu": GET_INVOLVED_MENU,
            "active_engagement_slug": "partnerships",

            "impact_statistics": (
                ImpactStatistic.objects
                .filter(is_active=True)
                .order_by("ordering", "id")[:3]
            ),
        }

        # Partnership enquiry form
        if request.method == "POST":

            form = PartnershipEnquiryForm(request.POST)

            if form.is_valid():

                enquiry = form.save()

                engagement_labels = dict(
                    PartnershipEnquiry.ENGAGEMENT_CHOICES
                )

                selected_types = ", ".join(
                    engagement_labels.get(item, item)
                    for item in enquiry.engagement_types
                )

                subject = (
                    f"New Partnership Enquiry - "
                    f"{enquiry.organisation_name}"
                )

                email_message = f"""
A new partnership enquiry has been submitted through the MMC website.

Organisation: {enquiry.organisation_name}
Organisation Type: {enquiry.get_organisation_type_display()}

Contact Person: {enquiry.contact_person}
Role: {enquiry.role}
Email: {enquiry.email}
Phone: {enquiry.phone}

Partnership Interests: {selected_types}

Country / District: {enquiry.country_or_district}
Expected Timeline: {enquiry.expected_timeline}

Message:
{enquiry.message}

How They Heard About MMC:
{enquiry.get_how_did_you_hear_display()}

Safeguarding Acknowledged:
{enquiry.safeguarding_acknowledged}

Submitted At: {enquiry.submitted_at}
"""

                send_mail(
                    subject=subject,
                    message=email_message,
                    from_email=getattr(
                        settings,
                        "DEFAULT_FROM_EMAIL",
                        None
                    ),
                    recipient_list=[
                        "partnership@mmcintnl.org"
                    ],
                    fail_silently=True,
                )

                messages.success(
                    request,
                    "Thank you for your interest in partnering with MMC. "
                    "Your enquiry has been submitted successfully."
                )

                return redirect(
                    request.path + "#enquiry-form"
                )

        else:
            form = PartnershipEnquiryForm()

        context["partnership_form"] = form

        if slug == "suppliers-contractors":
            context["testimonials"] = get_published_testimonials(
                "supply_for_us"
            )

        if slug == "partnerships":
            context["testimonials"] = get_published_testimonials(
                "partner_with_us"
            )

        return render(
            request,
            "engagement/partnerships.html",
            context
        )

    # ==========================================
    # OTHER ENGAGEMENT PAGES
    # Uses the existing EngagementPage model
    # ==========================================

    page = get_object_or_404(
        EngagementPage,
        slug=slug,
        is_published=True
    )

    page_templates = {
        "donate-support": "engagement/donate_support.html",
        "customers-clients": "engagement/clients.html",
    }

    template_name = page_templates.get(
        slug,
        "engagement/engagement_page.html"
    )

    context = {
        "page": page,
        "menu": GET_INVOLVED_MENU,
        "get_involved_menu": GET_INVOLVED_MENU,
        "active_engagement_slug": slug,
    }

    return render(
        request,
        template_name,
        context
    )




# ==========================================
# FUND US / DONATE SUPPORT PAGE
# ==========================================

def donate_support(request):

    context = {
        "get_involved_menu": GET_INVOLVED_MENU,
        "active_engagement_slug": "fund-us",
        "testimonials": get_published_testimonials("fund_us"),
    }

    return render(
        request,
        "engagement/donate_support.html",
        context
    )



def volunteer_opportunities(request):

    # -----------------------------------------
    # Existing Volunteer Opportunity Data
    # -----------------------------------------
    featured_opportunity = VolunteerOpportunity.objects.filter(
        is_open=True
    ).exclude(
        slug=""
    ).order_by("ordering", "title").first()

    # -----------------------------------------
    # Career Board Statistics
    # -----------------------------------------
    career_queryset = JobVacancy.objects.all()

    inactive_statuses = ["closed", "cancelled", "filled"]

    active_careers = career_queryset.exclude(
        status__in=inactive_statuses
    )

    total_open_count = active_careers.count()

    volunteer_count = active_careers.filter(
        employment_type="volunteer"
    ).count()

    internship_count = active_careers.filter(
        employment_type="internships"
    ).count()

    staff_count = active_careers.filter(
        employment_type="jobs"
    ).count()

    consultant_count = active_careers.filter(
        employment_type="consulting"
    ).count()

    # -----------------------------------------
    # Four Career Board Filters
    # -----------------------------------------
    selected_type = request.GET.get("type", "").strip()
    selected_location = request.GET.get("location", "").strip()
    selected_functional_area = request.GET.get(
        "functional_area", ""
    ).strip()
    selected_status = request.GET.get("status", "").strip()

    vacancies = career_queryset

    if selected_type:
        vacancies = vacancies.filter(
            employment_type=selected_type
        )

    if selected_location:
        vacancies = vacancies.filter(
            location=selected_location
        )

    if selected_functional_area:
        vacancies = vacancies.filter(
            functional_area=selected_functional_area
        )

    if selected_status:
        vacancies = vacancies.filter(
            status=selected_status
        )

    vacancies = vacancies.order_by(
        "ordering",
        "title"
    )

    # -----------------------------------------
    # Voices of MMC Testimonials
    # -----------------------------------------
    # testimonials = MMCTestimonial.objects.filter(
    #     is_active=True,
    #     is_published=True,
    #     consent_confirmed=True,
    # ).order_by(
    #     "ordering",
    #     "-created_at"
    # )

    testimonials = get_published_testimonials("work_for_us")

    # -----------------------------------------
    # Page Context
    # -----------------------------------------
    context = {
        "get_involved_menu": GET_INVOLVED_MENU,
        "active_engagement_slug": "volunteer",

        # Existing featured opportunity
        "featured_opportunity": featured_opportunity,

        # Career Board data
        "vacancies": vacancies,

        # Career Board counters
        "total_open_count": total_open_count,
        "volunteer_count": volunteer_count,
        "internship_count": internship_count,
        "staff_count": staff_count,
        "consultant_count": consultant_count,

        # Filter choices
        "type_choices": JobVacancy.TYPE_CHOICES,
        "location_choices": JobVacancy.LOCATION_CHOICES,
        "functional_area_choices": JobVacancy.FUNCTIONAL_AREA_CHOICES,
        "status_choices": JobVacancy.STATUS_CHOICES,

        # Selected filters
        "selected_type": selected_type,
        "selected_location": selected_location,
        "selected_functional_area": selected_functional_area,
        "selected_status": selected_status,

        # Voices of MMC
        "testimonials": testimonials,
    }

    return render(
        request,
        "engagement/volunteer_opportunities.html",
        context
    )




def job_vacancies(request):
    vacancies = JobVacancy.objects.all()

    # Type filter
    selected_type = request.GET.get("type", "").strip()
    if selected_type:
        vacancies = vacancies.filter(
            employment_type=selected_type
        )

    # Location filter
    selected_location = request.GET.get("location", "").strip()
    if selected_location:
        vacancies = vacancies.filter(
            location=selected_location
        )

    # Functional Area filter
    selected_functional_area = request.GET.get(
        "functional_area", ""
    ).strip()

    if selected_functional_area:
        vacancies = vacancies.filter(
            functional_area=selected_functional_area
        )

    # Status filter
    selected_status = request.GET.get("status", "").strip()
    if selected_status:
        vacancies = vacancies.filter(
            status=selected_status
        )

    vacancies = vacancies.order_by(
        "ordering",
        "title",
    )

    context = {
        "vacancies": vacancies,
        "get_involved_menu": GET_INVOLVED_MENU,

        "type_choices": JobVacancy.TYPE_CHOICES,
        "location_choices": JobVacancy.LOCATION_CHOICES,
        "functional_area_choices": JobVacancy.FUNCTIONAL_AREA_CHOICES,
        "status_choices": JobVacancy.STATUS_CHOICES,

        "selected_type": selected_type,
        "selected_location": selected_location,
        "selected_functional_area": selected_functional_area,
        "selected_status": selected_status,
    }

    return render(
        request,
        "engagement/job_vacancies.html",
        context,
    )



def job_application(request, slug):
    vacancy = get_object_or_404(
        JobVacancy,
        slug=slug,
        is_open=True,
    )

    # Check application deadline
    if vacancy.closing_date:
        from django.utils import timezone

        if vacancy.closing_date < timezone.localdate():
            messages.error(
                request,
                "The application deadline for this vacancy has passed.",
            )
            return redirect("engagement:volunteer_opportunities")

    if request.method == "POST":
        form = JobApplicationForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():
            application = form.save(commit=False)
            application.vacancy = vacancy
            application.save()

            # ---------------------------------
            # Admin Email Notification
            # ---------------------------------
            try:
                applicant_details = []

                for field in application._meta.fields:

                    if field.name in [
                        "id",
                        "vacancy",
                        "created_at",
                        "updated_at",
                    ]:
                        continue

                    value = getattr(application, field.name, None)

                    if value is None or value == "":
                        continue

                    # Display choice labels instead of raw values
                    display_method = getattr(
                        application,
                        f"get_{field.name}_display",
                        None,
                    )

                    if callable(display_method):
                        value = display_method()

                    # Handle uploaded files
                    elif field.get_internal_type() == "FileField":
                        value = value.name if value else "Not provided"

                    applicant_details.append(
                        f"{field.verbose_name.title()}: {value}"
                    )

                subject = (
                    f"New Job Application: {vacancy.title}"
                )

                email_message = f"""
A new job application has been submitted through the MMC International website.

JOB INFORMATION
------------------------------
Position: {vacancy.title}
Location: {vacancy.location}

APPLICANT INFORMATION
------------------------------
{chr(10).join(applicant_details)}

------------------------------
Please log in to the MMC Admin Panel to review the complete application and uploaded documents.

MMC International
Website: https://mmcintnl.org
"""

                send_mail(
                    subject=subject,
                    message=email_message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=["connect@mmcintnl.org"],
                    fail_silently=False,
                )

            except Exception:
                logger.exception(
                    "Job application email notification failed."
                )

            # ---------------------------------
            # Visitor Success Message
            # ---------------------------------
            messages.success(
                request,
                "Your application for "
                f"{vacancy.title} has been submitted successfully. "
                "Thank you for your interest in MMC International. "
                "Our team will review your application."
            )

            return redirect(
                "engagement:volunteer_opportunities"
            )

    else:
        form = JobApplicationForm()

    return render(
        request,
        "engagement/job_application_form.html",
        {
            "vacancy": vacancy,
            "form": form,
            "get_involved_menu": GET_INVOLVED_MENU,
        },
    )



def volunteer_application(request, slug):
    opportunity = get_object_or_404(
        VolunteerOpportunity,
        slug=slug,
        is_open=True,
    )

    # Staff / Career applications use the Job Application form.
    if opportunity.opportunity_type == "staff":
        vacancy = JobVacancy.objects.filter(
            slug=slug,
            is_open=True,
        ).first()

        if vacancy is None:
            messages.error(
                request,
                "This career opportunity is not linked to a Job Vacancy record yet. Please add the vacancy in Admin.",
            )
            return redirect("engagement:job_vacancies")

        return redirect(
            "engagement:job_application",
            slug=vacancy.slug,
        )

    # Check the deadline for volunteer, internship, and consultant.
    if opportunity.deadline:
        from django.utils import timezone

        if opportunity.deadline < timezone.localdate():
            messages.error(
                request,
                "The application deadline for this opportunity has passed.",
            )
            return redirect("engagement:volunteer_opportunities")

    # Process the volunteer application form.
    if request.method == "POST":
        form = VolunteerApplicationForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():
            application = form.save(commit=False)
            application.opportunity = opportunity
            application.save()

            messages.success(
                request,
                "Your application has been submitted successfully.",
            )

            return redirect("engagement:volunteer_opportunities")

    else:
        form = VolunteerApplicationForm()

    return render(
        request,
        "engagement/volunteer_application_form.html",
        {
            "opportunity": opportunity,
            "form": form,
            "get_involved_menu": GET_INVOLVED_MENU,
            "active_engagement_slug": "join-our-team",
        },
    )



def job_vacancy_detail(request, slug):
    vacancy = get_object_or_404(
        JobVacancy,
        slug=slug
    )

    context = {
        "vacancy": vacancy,
        "get_involved_menu": GET_INVOLVED_MENU,
        "active_engagement_slug": "volunteer",
    }

    return render(
        request,
        "engagement/job_vacancy_detail.html",
        context
    )



# ==========================================================
# PUBLIC VOICES OF MMC TESTIMONIAL SUBMISSION
# ==========================================================

def testimonial_submit(request):

    if request.method == "POST":
        form = PublicMMCTestimonialForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():

            testimonial = form.save(commit=False)

            # Public submissions must always remain drafts.
            testimonial.is_published = False
            testimonial.is_featured = False
            testimonial.show_on = []
            testimonial.ordering = 0

            # Keep the legacy active status.
            testimonial.is_active = True

            testimonial.save()

            messages.success(
                request,
                "Thank you for sharing your experience with MMC. "
                "Your testimonial has been submitted for review."
            )

            return redirect("engagement:testimonial_submit")

    else:
        form = PublicMMCTestimonialForm()

    context = {
        "form": form,
        "menu": GET_INVOLVED_MENU,
        "get_involved_menu": GET_INVOLVED_MENU,
    }

    return render(
        request,
        "engagement/testimonial_submission.html",
        context,
    )


def get_published_testimonials(page):
    return MMCTestimonial.objects.filter(
        is_active=True,
        is_published=True,
        consent_confirmed=True,
        show_on__contains=[page],
    ).order_by(
        "ordering",
        "-created_at",
    )


