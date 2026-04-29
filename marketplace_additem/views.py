from django.views import View
from django.shortcuts import render
from django.db.models import Q

from marketplace_additem.models import Item, ImageIndex


class MarketAddItemView(View):

    def get(self, request):

        query = request.GET.get("q", "").strip()
        category = request.GET.get("category", "").strip()

        # -------------------------
        # BASE QUERYSET
        # -------------------------
        items = Item.objects.all()

        # -------------------------
        # CATEGORY FILTER
        # -------------------------
        if category:
            items = items.filter(category=category)

        # -------------------------
        # KEYWORD SEARCH
        # -------------------------
        if query:
            words = query.split()

            q_filter = Q()
            for word in words:
                q_filter |= Q(title__icontains=word)
                q_filter |= Q(description__icontains=word)

            # MAIN DB MATCHES
            main_matches = items.filter(q_filter)

            # INDEX DB MATCHES
            index_matches = ImageIndex.objects.using("index_db").filter(
                search_text__icontains=query
            )

            item_ids = list(index_matches.values_list("item_id", flat=True))

            # COMBINE SAFELY
            items = Item.objects.filter(
                Q(id__in=item_ids) | Q(id__in=main_matches.values_list("id", flat=True))
            )

        # -------------------------
        # FINAL ORDERING
        # -------------------------
        items = items.distinct().order_by("-created_at")

        return render(request, "marketplace_searchitem.html", {
            "items": items,
            "query": query,
            "selected_category": category,
        })