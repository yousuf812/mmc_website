
from django.shortcuts import get_object_or_404, render

from .models import SectorPage
from resources.models import Publication
from news.models import NewsArticle


# =========================================================
# 1. SECTOR LIST PAGE
# =========================================================

def sector_list(request):
    """
    Display all published sector pages.
    """

    sector_pages = (
        SectorPage.objects
        .filter(is_published=True)
        .prefetch_related(
            "priority_selections__priority",
            "delivery_approach_selections__delivery_approach",
            "sdg_selections__sdg",
            "location_selections__location",
        )
        .order_by("ordering", "sector_name")
    )

    context = {
        "sector_pages": sector_pages,
        "page_title": "Our Focus Areas",
        "page_subtitle": (
            "Discover how MMC works with communities "
            "to build resilience and create lasting change."
        ),
    }

    return render(
        request,
        "sectors/sector_list.html",
        context,
    )


# =========================================================
# 2. SECTOR DETAIL PAGE
# =========================================================

def sector_detail(request, slug):
    """
    Display an individual sector detail page.
    """

    # -----------------------------------------------------
    # GET PUBLISHED SECTOR
    # -----------------------------------------------------

    sector = get_object_or_404(
        SectorPage.objects
        .filter(is_published=True)
        .prefetch_related(
            "priority_selections__priority",
            "delivery_approach_selections__delivery_approach",
            "sdg_selections__sdg",
            "location_selections__location",
            "headline_statistics",
            "aims__priority",
            "interventions",
            "beneficiary_groups",
            "impact_statistics",
            "partners",
            "project_links__project",
            "additional_links",
            "related_sector_selections__related_sector",
        ),
        slug=slug,
    )

    # -----------------------------------------------------
    # PREVIOUS AND NEXT SECTOR
    # -----------------------------------------------------

    published_sectors = list(
        SectorPage.objects
        .filter(is_published=True)
        .order_by("ordering", "sector_name")
    )

    current_index = next(
        (
            index
            for index, item in enumerate(published_sectors)
            if item.pk == sector.pk
        ),
        None,
    )

    previous_sector = None
    next_sector = None

    if current_index is not None:

        if current_index > 0:
            previous_sector = published_sectors[current_index - 1]

        if current_index < len(published_sectors) - 1:
            next_sector = published_sectors[current_index + 1]

    # -----------------------------------------------------
    # FEATURED PROJECTS
    # -----------------------------------------------------

    project_links = (
        sector.project_links
        .filter(project__is_published=True)
        .select_related("project")
        .order_by("ordering", "-project__created_at")
    )

    if sector.use_manual_featured_projects:

        featured_projects = project_links.filter(
            is_featured=True
        )

    else:

        featured_projects = project_links[:3]

    # -----------------------------------------------------
    # GET PUBLISHED PROJECT IDS CONNECTED TO THIS SECTOR
    # -----------------------------------------------------

    sector_project_ids = (
        sector.project_links
        .filter(project__is_published=True)
        .values_list("project_id", flat=True)
    )

    # -----------------------------------------------------
    # AUTOMATIC PUBLICATIONS
    # -----------------------------------------------------
    # Publications will appear automatically when:
    # 1. Publication is published.
    # 2. Publication is connected to a project.
    # 3. That project is connected to this sector.

    publications = (
        Publication.objects
        .filter(
            projects__in=sector_project_ids,
            is_published=True,
        )
        .distinct()
        .order_by(
            "-published_at",
            "ordering",
            "-created_at",
        )
    )

    # -----------------------------------------------------
    # AUTOMATIC NEWS AND UPDATES
    # -----------------------------------------------------

    related_news = (
        NewsArticle.objects
        .filter(
            projects__in=sector_project_ids,
            is_published=True,
        )
        .exclude(category="field_story")
        .distinct()
        .order_by(
            "-published_at",
            "ordering",
            "-created_at",
        )
    )

    # -----------------------------------------------------
    # AUTOMATIC IMPACT STORIES
    # -----------------------------------------------------

    impact_stories = (
        NewsArticle.objects
        .filter(
            projects__in=sector_project_ids,
            is_published=True,
            category="field_story",
        )
        .distinct()
        .order_by(
            "-published_at",
            "ordering",
            "-created_at",
        )
    )

    # -----------------------------------------------------
    # RELATED SECTORS
    # -----------------------------------------------------

    related_sectors = (
        sector.related_sector_selections
        .filter(
            related_sector__is_published=True
        )
        .select_related("related_sector")
        .order_by("ordering")
    )

    # -----------------------------------------------------
    # PAGE CONTEXT
    # -----------------------------------------------------

    context = {
        # Main sector
        "sector": sector,

        # Previous and next navigation
        "previous_sector": previous_sector,
        "next_sector": next_sector,

        # Featured projects
        "featured_projects": featured_projects,

        # Automatic evidence and resources
        "publications": publications,
        "related_news": related_news,
        "impact_stories": impact_stories,

        # Related sectors
        "related_sectors": related_sectors,
    }

    return render(
        request,
        "sectors/sector_detail.html",
        context,
    )
