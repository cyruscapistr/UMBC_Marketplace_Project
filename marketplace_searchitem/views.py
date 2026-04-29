from django.views import View
from django.shortcuts import render
from django.db.models import Q
from marketplace_additem.models import Item, ImageIndex


class MarketSearchView(View):
    def get(self, request):

        # -------------------------
        # INPUTS
        # -------------------------
        query = request.GET.get("q", "").strip()
        category = request.GET.get("category", "").strip()

        # -------------------------
        # BASE ITEMS
        # -------------------------
        items = list(Item.objects.all())

        # -------------------------
        # CATEGORY FILTER (BUTTONS)
        # -------------------------
        if category:
            items = [item for item in items if item.category == category]

        # -------------------------
        # KEYWORD SEARCH
        # -------------------------
        if query:
            words = query.split()

            # --- MAIN DB ---
            q = Q()
            for word in words:
                q |= Q(title__icontains=word)
                q |= Q(description__icontains=word)

            main_matches = list(Item.objects.filter(q))

            # --- INDEX DB ---
            index_q = Q()
            for word in words:
                index_q |= Q(search_text__icontains=word)

            index_ids = list(
                ImageIndex.objects.using("index_db")
                .filter(index_q)
                .values_list("item_id", flat=True)
            )

            index_matches = list(Item.objects.filter(id__in=index_ids))

            # --- MERGE ---
            items = main_matches + index_matches

        # -------------------------
        # REMOVE DUPLICATES
        # -------------------------
        seen = set()
        final_items = []

        for item in items:
            if item.id not in seen:
                final_items.append(item)
                seen.add(item.id)

        # -------------------------
        # SORT
        # -------------------------
        final_items.sort(key=lambda x: x.created_at, reverse=True)

        return render(request, "marketplace_searchitem.html", {
            "items": final_items,
            "query": query,
            "selected_category": category,
            "user": request.user
        })