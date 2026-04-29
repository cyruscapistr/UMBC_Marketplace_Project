from django.views import View
from django.shortcuts import render
from marketplace_additem.models import Item
from django.db.models import Q


class MarketSearchView(View):

    def get(self, request):

        query = request.GET.get("q", "").strip()
        category = request.GET.get("category", "").strip()

        print("QUERY:", query)
        print("CATEGORY:", category)

        # -------------------------
        # BASE QUERYSET
        # -------------------------
        items = Item.objects.all()

        # -------------------------
        # CATEGORY FILTER (always applied if selected)
        # -------------------------
        if category:
            items = items.filter(category=category)

        # -------------------------
        # KEYWORD SEARCH (ONLY ON BUTTON SUBMIT)
        # -------------------------
        if query:
            words = query.split()

            q = Q()
            for word in words:
                q |= Q(title__icontains=word)
                q |= Q(description__icontains=word)

            items = items.filter(q)

        # -------------------------
        # FINAL ORDERING
        # -------------------------
        items = items.distinct().order_by("-created_at")

        return render(request, "marketplace_searchitem.html", {
            "items": items,
            "query": query,
            "selected_category": category,
        })