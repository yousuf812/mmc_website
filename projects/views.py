
from django.shortcuts import get_object_or_404, render
from django.db.models import Q

from pages.models import StrategicPriority, ImpactStatistic

from .models import (
    WhatWeDoPage,
    DeliveryEngine,
    CrossCuttingCommitment,
    Project,
    ProjectPriority,
    ProjectSector,
    SDG,
    ImpactMetric,
)
from sectors.models import SectorPage
from resources.models import Publication
from news.models import NewsArticle
from django.db.models import Prefetch
from projects.models import ProjectTestimonial

# ============================================================
# SHARED PROJECT QUERYSET
# ============================================================

def published_projects_queryset():
    """
    Common published-project queryset.

    Includes both the new ordered selection relationships
    and the legacy relationships for backward compatibility.
    """

    return (
        Project.objects
        .filter(is_published=True)
        .select_related("priority")
        .prefetch_related(
            "sectors",
            "sdgs",
            "delivery_engines",
            "priority_selections__priority",
            "sector_selections__sector",
            "delivery_engine_selections__delivery_engine",
            "sdg_selections__sdg",
            "at_a_glance_items",
            "activity_photos",
            "testimonials",
            "gallery_images",
            "additional_links",
        )
    )


# ============================================================
# ORDERED PROJECT CLASSIFICATION FILTERS
# ============================================================

def filter_projects_by_priority(queryset, priority_id):
    if priority_id.isdigit():
        queryset = queryset.filter(
            Q(priority_selections__priority_id=priority_id)
            | Q(priority_id=priority_id)
        )

    return queryset


def filter_projects_by_sector(queryset, sector_id):
    if sector_id.isdigit():
        queryset = queryset.filter(
            Q(sector_selections__sector_id=sector_id)
            | Q(sectors__id=sector_id)
        )

    return queryset


def filter_projects_by_sdg(queryset, sdg_id):
    if sdg_id.isdigit():
        queryset = queryset.filter(
            Q(sdg_selections__sdg_id=sdg_id)
            | Q(sdgs__id=sdg_id)
        )

    return queryset


def filter_projects_by_delivery(queryset, delivery_id):
    if delivery_id.isdigit():
        queryset = queryset.filter(
            Q(delivery_engine_selections__delivery_engine_id=delivery_id)
            | Q(delivery_engines__id=delivery_id)
        )

    return queryset


# ============================================================
# 1. WHAT WE DO
# ============================================================

def what_we_do(request):

    # ==========================================
    # 1. What We Do Page Settings
    # ==========================================

    page = WhatWeDoPage.objects.filter(
        is_published=True
    ).first()


    # ==========================================
    # 2. Strategic Priorities
    # ==========================================

    priorities = (
        StrategicPriority.objects
        .filter(is_active=True)
        .prefetch_related("actions")
        .order_by("ordering", "number")
    )


    # ==========================================
    # 3. Focus Areas / Sector Pages
    # ==========================================

    sectors = (
        SectorPage.objects.all()
        .order_by("ordering", "sector_name")
    )


    # ==========================================
    # 4. Individual Focus Area Images
    # ==========================================

    sector_emergency = SectorPage.objects.filter(
        sector_name="emergency-response-and-protection"
    ).first()

    sector_wash = SectorPage.objects.filter(
        sector_name="water-sanitation-and-hygiene"
    ).first()

    sector_food = SectorPage.objects.filter(
        sector_name="food-security-and-livelihoods"
    ).first()

    sector_health = SectorPage.objects.filter(
        sector_name="health-and-nutrition"
    ).first()

    sector_education = SectorPage.objects.filter(
        sector_name="education-and-skills-development"
    ).first()

    sector_economic = SectorPage.objects.filter(
        sector_name="economic-empowerment-and-inclusive-growth"
    ).first()

    sector_governance = SectorPage.objects.filter(
        sector_name="good-governance"
    ).first()

    sector_climate = SectorPage.objects.filter(
        sector_name="climate-and-disaster-resilience"
    ).first()


    # ==========================================
    # 5. Delivery Engines
    # ==========================================

    delivery_engines = (
        DeliveryEngine.objects
        .filter(is_active=True)
        .order_by("ordering", "name")
    )


    # ==========================================
    # 6. Cross-Cutting Commitments
    # ==========================================

    commitments = (
        CrossCuttingCommitment.objects
        .filter(is_published=True)
        .order_by("ordering", "title")
    )


    # ==========================================
    # 7. Context
    # ==========================================

    context = {
        "page": page,

        "priorities": priorities,

        "sectors": sectors,

        "sector_emergency": sector_emergency,
        "sector_wash": sector_wash,
        "sector_food": sector_food,
        "sector_health": sector_health,
        "sector_education": sector_education,
        "sector_economic": sector_economic,
        "sector_governance": sector_governance,
        "sector_climate": sector_climate,

        "delivery_engines": delivery_engines,

        "commitments": commitments,
    }


    # ==========================================
    # 8. Render Template
    # ==========================================

    return render(
        request,
        "projects/what_we_do.html",
        context
    )

# ============================================================
# 2. OUR PROJECTS / PROJECT LIST
# ============================================================

def project_list(request):

    projects = (
        published_projects_queryset()
        .order_by(
            "-is_featured",
            "ordering",
            "-start_date",
            "title",
        )
    )

    # --------------------------------------------------------
    # SEARCH
    # --------------------------------------------------------

    search_query = request.GET.get("q", "").strip()

    if search_query:
        projects = projects.filter(
            Q(title__icontains=search_query)
            | Q(subtitle__icontains=search_query)
            | Q(project_code__icontains=search_query)
            | Q(short_description__icontains=search_query)
            | Q(description__icontains=search_query)
            | Q(location__icontains=search_query)
            | Q(country__icontains=search_query)
            | Q(client__icontains=search_query)
            | Q(donor__icontains=search_query)
            | Q(parent_programme__icontains=search_query)
            | Q(implementing_organisation__icontains=search_query)
            | Q(client_donor__icontains=search_query)
        )

    # --------------------------------------------------------
    # PRIORITY FILTER
    # --------------------------------------------------------

    priority_id = request.GET.get("priority", "").strip()

    projects = filter_projects_by_priority(
        projects,
        priority_id,
    )

    # --------------------------------------------------------
    # SECTOR FILTER
    # --------------------------------------------------------

    sector_id = request.GET.get("sector", "").strip()

    projects = filter_projects_by_sector(
        projects,
        sector_id,
    )

    # --------------------------------------------------------
    # SDG FILTER
    # --------------------------------------------------------

    sdg_id = request.GET.get("sdg", "").strip()

    projects = filter_projects_by_sdg(
        projects,
        sdg_id,
    )

    # --------------------------------------------------------
    # DELIVERY APPROACH FILTER
    # --------------------------------------------------------

    delivery_engine_id = request.GET.get(
        "delivery_engine",
        "",
    ).strip()

    projects = filter_projects_by_delivery(
        projects,
        delivery_engine_id,
    )

    # --------------------------------------------------------
    # PROJECT STATUS FILTER
    # --------------------------------------------------------

    status = request.GET.get("status", "").strip()

    allowed_statuses = {
        "planned",
        "active",
        "completed",
        "archived",
    }

    if status in allowed_statuses:
        projects = projects.filter(project_status=status)

    # --------------------------------------------------------
    # FILTER OPTIONS
    # --------------------------------------------------------

    # New ProjectPriority model is used for project filtering.
    priorities = (
        ProjectPriority.objects
        .filter(is_active=True)
        .order_by("ordering", "name")
    )

    sectors = (
        ProjectSector.objects
        .filter(is_active=True)
        .order_by("ordering", "name")
    )

    sdgs = (
        SDG.objects
        .filter(is_active=True)
        .order_by("ordering", "number")
    )

    delivery_engines = (
        DeliveryEngine.objects
        .filter(is_active=True)
        .order_by("ordering", "name")
    )

    # Existing organisation-wide homepage statistics retained.
    statistics = (
        ImpactStatistic.objects
        .filter(is_active=True)
        .order_by("ordering")
    )

    context = {
        "projects": projects.distinct(),

        "priorities": priorities,
        "sectors": sectors,
        "sdgs": sdgs,
        "delivery_engines": delivery_engines,

        "statistics": statistics,

        "search_query": search_query,

        "selected_priority": priority_id,
        "selected_sector": sector_id,
        "selected_sdg": sdg_id,
        "selected_delivery_engine": delivery_engine_id,
        "selected_status": status,

        "active_work_section": "projects",
    }

    return render(
        request,
        "projects/project_list.html",
        context,
    )


# ============================================================
# 3. RELATED PROJECTS
# ============================================================

def get_related_projects(project, limit=3):
    """
    Buyer requirement:

    1. Manual related projects take priority.
    2. If no manual selection exists:
       - Same primary sector first.
       - Same primary priority second.
       - Most recent published projects next.
    3. Never include the current project.
    4. Return a maximum of three projects.
    """

    # --------------------------------------------------------
    # MANUAL OVERRIDE
    # --------------------------------------------------------

    manual_projects = list(
        project.related_projects
        .filter(is_published=True)
        .order_by("ordering", "title")[:limit]
    )

    if manual_projects:
        return manual_projects

    # --------------------------------------------------------
    # AUTOMATIC RECOMMENDATIONS
    # --------------------------------------------------------

    candidates = (
        published_projects_queryset()
        .exclude(pk=project.pk)
    )

    selected = []
    selected_ids = set()

    def add_candidates(queryset):
        for item in queryset:
            if item.pk not in selected_ids:
                selected.append(item)
                selected_ids.add(item.pk)

            if len(selected) >= limit:
                return

    recommendation_order = (
        "-start_date",
        "-created_at",
        "title",
    )

    # Same primary sector first.
    primary_sector = project.primary_sector

    if primary_sector:
        sector_matches = (
            candidates
            .filter(
                Q(
                    sector_selections__sector_id=primary_sector.pk
                )
                | Q(sectors__id=primary_sector.pk)
            )
            .distinct()
            .order_by(*recommendation_order)
        )

        add_candidates(sector_matches)

    # Same primary priority second.
    if len(selected) < limit:

        primary_priority = project.primary_priority

        if primary_priority:
            priority_matches = (
                candidates
                .filter(
                    Q(
                        priority_selections__priority_id=primary_priority.pk
                    )
                    | Q(priority_id=primary_priority.pk)
                )
                .distinct()
                .order_by(*recommendation_order)
            )

            add_candidates(priority_matches)

    # Most recent published projects fill the remaining slots.
    if len(selected) < limit:

        latest_projects = (
            candidates
            .order_by(*recommendation_order)
        )

        add_candidates(latest_projects)

    return selected[:limit]


# ============================================================
# 4. PREVIOUS AND NEXT PROJECT NAVIGATION
# ============================================================

def get_project_navigation(project):
    """
    Previous and next projects are determined by:
    ordering ASC, then title ASC.
    """

    previous_project = (
        published_projects_queryset()
        .filter(
            Q(ordering__lt=project.ordering)
            | Q(
                ordering=project.ordering,
                title__lt=project.title,
            )
        )
        .order_by("-ordering", "-title")
        .first()
    )

    next_project = (
        published_projects_queryset()
        .filter(
            Q(ordering__gt=project.ordering)
            | Q(
                ordering=project.ordering,
                title__gt=project.title,
            )
        )
        .order_by("ordering", "title")
        .first()
    )

    return previous_project, next_project


# ============================================================
# 5. PROJECT DETAILS
# ============================================================

def project_detail(request, slug):

    project = get_object_or_404(
        published_projects_queryset(),
        slug=slug,
    )

    # --------------------------------------------------------
    # AT A GLANCE
    # Show the block only if at least three figures exist.
    # --------------------------------------------------------

    at_a_glance_items = list(
        project.at_a_glance_items.all()
    )

    show_at_a_glance = len(at_a_glance_items) >= 3

    if not show_at_a_glance:
        at_a_glance_items = []

    # --------------------------------------------------------
    # ACTIVITY PHOTOS
    # Only consent-confirmed photos are public.
    # --------------------------------------------------------

    activity_photos = (
        project.activity_photos
        .filter(consent_confirmed=True)
        .order_by("ordering", "id")
    )

    # --------------------------------------------------------
    # TESTIMONIALS
    # Only consent-confirmed testimonials are public.
    # --------------------------------------------------------

    testimonials = (
        project.testimonials
        .filter(consent_confirmed=True)
        .order_by("ordering", "id")
    )

    # --------------------------------------------------------
    # PHOTO GALLERY
    # Only consent-confirmed images are public.
    # --------------------------------------------------------

    gallery_images = (
        project.gallery_images
        .filter(consent_confirmed=True)
        .order_by("ordering", "id")
    )

    # --------------------------------------------------------
    # ADDITIONAL LINKS
    # --------------------------------------------------------

    additional_links = (
        project.additional_links
        .all()
        .order_by("ordering", "id")
    )

        # --------------------------------------------------------
    # EVIDENCE AND RESOURCES
    # --------------------------------------------------------

    # Published publications linked to this project.
    publications = (
        Publication.objects
        .filter(
            projects=project,
            is_published=True,
        )
        .order_by("-published_at", "ordering", "-created_at")
        .distinct()
    )

    # Published news and updates linked to this project.
    related_news = (
        NewsArticle.objects
        .filter(
            projects=project,
            is_published=True,
        )
        .exclude(category="field_story")
        .order_by("-published_at", "ordering", "-created_at")
        .distinct()
    )

    # Field stories are displayed as Impact Stories.
    impact_stories = (
        NewsArticle.objects
        .filter(
            projects=project,
            is_published=True,
            category="field_story",
        )
        .order_by("-published_at", "ordering", "-created_at")
        .distinct()
    )

    # --------------------------------------------------------
    # CLASSIFICATIONS
    # The first selected item is the primary classification.
    # --------------------------------------------------------

    priorities = project.ordered_priorities
    sectors = project.ordered_sectors
    delivery_approaches = project.ordered_delivery_engines
    sdgs = project.ordered_sdgs

    primary_priority = priorities[0] if priorities else None
    primary_sector = sectors[0] if sectors else None
    primary_delivery_approach = (
        delivery_approaches[0]
        if delivery_approaches
        else None
    )

    # --------------------------------------------------------
    # RELATED PROJECTS
    # --------------------------------------------------------

    related_projects = get_related_projects(
        project,
        limit=3,
    )

    # --------------------------------------------------------
    # PREVIOUS / NEXT PROJECT
    # --------------------------------------------------------

    previous_project, next_project = get_project_navigation(
        project
    )

    # --------------------------------------------------------
    # BENEFICIARIES
    # --------------------------------------------------------

    beneficiaries = {
        "direct_number": project.direct_beneficiaries_number,
        "direct_description": project.direct_beneficiaries_description,
        "indirect_number": project.indirect_beneficiaries_number,
        "indirect_description": project.indirect_beneficiaries_description,
        "target_number": project.target_group_number,
        "target_description": project.target_group_description,
    }

    # --------------------------------------------------------
    # PROJECT INFORMATION
    # --------------------------------------------------------

    project_information = {
        "project_code": project.project_code,
        "title": project.title,
        "client": project.client,
        "donor": project.donor,
        "parent_programme": project.parent_programme,
        "implementing_organisation": project.implementing_organisation,
        "delivery_approaches": delivery_approaches,
        "sectors": sectors,
        "country": project.country,
        "location": project.location,
        "start_date": project.start_date,
        "end_date": project.end_date,
        "status": project.public_status_display,
        "target_group": project.target_group_description,
    }

    context = {
        "project": project,

        # Hero classifications
        "primary_priority": primary_priority,
        "primary_sector": primary_sector,
        "primary_delivery_approach": primary_delivery_approach,

        # Main project sections
        "at_a_glance_items": at_a_glance_items,
        "show_at_a_glance": show_at_a_glance,

        "activity_photos": activity_photos,

        "beneficiaries": beneficiaries,

        "testimonials": testimonials,

        "sdgs": sdgs,

        "project_information": project_information,

        "gallery_images": gallery_images,
        "additional_links": additional_links,

        # Evidence and Resources
        "publications": publications,
        "related_news": related_news,
        "impact_stories": impact_stories,

        # Related projects and navigation
        "related_projects": related_projects,
        "previous_project": previous_project,
        "next_project": next_project,

        "active_work_section": "projects",
    }

    return render(
        request,
        "projects/project_detail.html",
        context,
    )


# ============================================================
# 6. OUR IMPACT
# Existing page retained with new classification support.
# ============================================================

def our_impact(request):

    completed_projects = (
        published_projects_queryset()
        .filter(project_status="completed")
    )

    priorities = (
        StrategicPriority.objects
        .filter(is_active=True)
        .prefetch_related(
            Prefetch(
                "impact_metrics",
                queryset=ImpactMetric.objects.filter(
                    is_published=True
                ).order_by("ordering", "title"),
            )
        )
        .order_by("ordering", "number")
    )

    # Published Publications
    publications = list(
        Publication.objects.filter(
            is_published=True
        ).order_by(
            "-is_featured",
            "-published_at",
            "ordering",
            "-created_at",
        )
    )

    # Featured Publication
    featured_publication = next(
        (item for item in publications if item.is_featured),
        publications[0] if publications else None
    )

    # Other Publications
    other_publications = [
        item for item in publications
        if featured_publication is None
        or item.pk != featured_publication.pk
    ][:4]

    # --------------------------------------------------------
    # KEYWORD SEARCH
    # --------------------------------------------------------

    search_query = request.GET.get("q", "").strip()

    if search_query:
        completed_projects = completed_projects.filter(
            Q(title__icontains=search_query)
            | Q(subtitle__icontains=search_query)
            | Q(short_description__icontains=search_query)
            | Q(description__icontains=search_query)
            | Q(location__icontains=search_query)
            | Q(country__icontains=search_query)
            | Q(client__icontains=search_query)
            | Q(donor__icontains=search_query)
            | Q(client_donor__icontains=search_query)
            | Q(impact_summary__icontains=search_query)
            | Q(success_story__icontains=search_query)
            | Q(achievements_and_results__icontains=search_query)
        )

    # --------------------------------------------------------
    # LOCATION FILTER
    # --------------------------------------------------------

    location = request.GET.get("location", "").strip()

    if location:
        completed_projects = completed_projects.filter(
            location__icontains=location
        )

    # --------------------------------------------------------
    # SECTOR FILTER
    # --------------------------------------------------------

    sector_id = request.GET.get("sector", "").strip()

    completed_projects = filter_projects_by_sector(
        completed_projects,
        sector_id,
    )

    completed_projects = (
        completed_projects
        .order_by(
            "-is_featured",
            "ordering",
            "-start_date",
            "title",
        )
        .distinct()
    )

    # --------------------------------------------------------
    # FILTER OPTIONS
    # --------------------------------------------------------

    sectors = (
        ProjectSector.objects
        .filter(is_active=True)
        .order_by("ordering", "name")
    )

    # --------------------------------------------------------
    # PUBLISHED IMPACT METRICS
    # --------------------------------------------------------

    impact_metrics = (
        ImpactMetric.objects
        .filter(is_published=True)
        .order_by("ordering", "title")
    )

    # --------------------------------------------------------
    # LEGACY SUCCESS STORIES
    # --------------------------------------------------------

    success_stories = (
        published_projects_queryset()
        .filter(project_status="completed")
        .exclude(success_story="")
        .order_by(
            "-is_featured",
            "ordering",
            "-start_date",
            "title",
        )
    )

    # --------------------------------------------------------
    # LEGACY TESTIMONIAL PROJECTS
    # --------------------------------------------------------

    legacy_testimonials = (
        published_projects_queryset()
        .filter(testimonial__gt="")
        .order_by(
            "-is_featured",
            "ordering",
            "-start_date",
            "title",
        )
    )

    # Total published project count
    total_projects_count = published_projects_queryset().count()

    # Latest published field story
    latest_field_story = (
            NewsArticle.objects
            .filter(
                is_published=True,
                category="field_story",
            )
            .order_by("-published_at", "ordering")
            .first()
    )

    # Latest completed project with a success story
    latest_success_story = (
            published_projects_queryset()
            .filter(project_status="completed")
            .exclude(success_story="")
            .order_by("-is_featured", "ordering", "-start_date", "title")
            .first()
    
     )

        # Section 6: In Their Own Words

    # 1. Latest Field Stories
    field_stories = (
        NewsArticle.objects
        .filter(
            is_published=True,
            category="field_story",
        )
        .order_by("-published_at", "ordering")[:3]
    )

    # 2. Consent-confirmed Community Testimonials
    community_testimonials = (
        ProjectTestimonial.objects
        .filter(
            consent_confirmed=True,
            project__in=published_projects_queryset(),
        )
        .select_related("project")
        .order_by("ordering", "id")[:3]
    )

    # 3. Project Video Stories
    video_stories = (
        published_projects_queryset()
        .exclude(video_url__isnull=True)
        .exclude(video_url="")
        .order_by("-is_featured", "ordering", "-id")[:3]
    )

    # Section 7: Reports that document our results

    reports = (
        Publication.objects
        .filter(is_published=True)
        .order_by("-is_featured", "-published_at", "ordering", "title")
    )

    featured_report = reports.first()

    other_reports = (
        reports.exclude(pk=featured_report.pk)[:4]
        if featured_report
        else Publication.objects.none()
    )

    context = {
        "active_work_section": "impact",
         "priorities": priorities,
        "completed_projects": completed_projects,
        "completed_projects_count": completed_projects.count(),

        "impact_metrics": impact_metrics,
        "success_stories": success_stories,

        # Keep the previous context key for existing templates.
        "testimonials": legacy_testimonials,

        "sectors": sectors,
        "search_query": search_query,
        "selected_sector": sector_id,
        "location_query": location,
         "featured_publication": featured_publication,
        "other_publications": other_publications,
        "publications_count": len(publications),
        "active_work_section": "impact",
        "total_projects_count": total_projects_count,
        "latest_field_story": latest_field_story,
        "latest_success_story": latest_success_story,
        "field_stories": field_stories,
        "community_testimonials": community_testimonials,
        "video_stories": video_stories,
        "featured_report": featured_report,
        "other_reports": other_reports,
        }

    return render(
        request,
        "projects/our_impact.html",
        context,
    )




# ============================================================
# OUR IMPACT EVIDENCE
# New independent page - reuses existing project models
# ============================================================

def our_impact_evidence(request):

    # --------------------------------------------------------
    # 1. SEARCH
    # --------------------------------------------------------

    search_query = request.GET.get("q", "").strip()
    location_query = request.GET.get("location", "").strip()
    selected_sector = request.GET.get("sector", "").strip()

    # --------------------------------------------------------
    # 2. FEATURED PUBLISHED PROJECTS
    # --------------------------------------------------------

    evidence_projects = (
        published_projects_queryset()
        .filter(is_featured=True)
    )

    # --------------------------------------------------------
    # 3. PROJECT SEARCH
    # --------------------------------------------------------

    if search_query:
        evidence_projects = evidence_projects.filter(
            Q(title__icontains=search_query)
            | Q(client__icontains=search_query)
            | Q(donor__icontains=search_query)
            | Q(client_donor__icontains=search_query)
            | Q(short_description__icontains=search_query)
            | Q(description__icontains=search_query)
            | Q(location__icontains=search_query)
            | Q(country__icontains=search_query)
            | Q(impact_summary__icontains=search_query)
            | Q(success_story__icontains=search_query)
        )

    # --------------------------------------------------------
    # 4. LOCATION FILTER
    # --------------------------------------------------------

    if location_query:
        evidence_projects = evidence_projects.filter(
            Q(location__icontains=location_query)
            | Q(country__icontains=location_query)
        )

    # --------------------------------------------------------
    # 5. SECTOR FILTER
    # --------------------------------------------------------

    evidence_projects = filter_projects_by_sector(
        evidence_projects,
        selected_sector,
    )

    evidence_projects = (
        evidence_projects
        .distinct()
        .order_by(
            "-is_featured",
            "ordering",
            "-start_date",
            "title",
        )
    )

    # --------------------------------------------------------
    # 6. SECTOR FILTER OPTIONS
    # --------------------------------------------------------

    sectors = (
        ProjectSector.objects
        .filter(is_active=True)
        .order_by("ordering", "name")
    )

    # --------------------------------------------------------
    # 7. EXISTING IMPACT METRICS
    # --------------------------------------------------------

    impact_metrics = (
        ImpactMetric.objects
        .filter(is_published=True)
        .order_by("ordering", "title")
    )

    # --------------------------------------------------------
    # 8. PAGE CONTEXT
    # --------------------------------------------------------

    context = {
        "evidence_projects": evidence_projects,
        "evidence_projects_count": evidence_projects.count(),

        "impact_metrics": impact_metrics,
        "sectors": sectors,

        "search_query": search_query,
        "location_query": location_query,
        "selected_sector": selected_sector,

        "active_work_section": "impact",
    }

    return render(
        request,
        "projects/our_impact_evidence.html",
        context,
    )

