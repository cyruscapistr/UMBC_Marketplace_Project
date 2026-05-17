#--------------------------------------------------------------------
#  UMBC MARKETPLACE PROJECT
#  Iris Melca Román Llanos
#  Cyrus Capistrano
#  Malek Hammad
#  Group #2 – Sapphire Group
#
#  Software Engineering, University of Maryland, Baltimore County
#  SENG 645 Advanced Software Engineering
#  Dr. Mohammad Samarah, Instructor
#  SPRING SEMESTER 2026
#----------------------------------------------------------------------

from django.views import View
from django.shortcuts import render
from django.db.models import Q
from marketplace_additem.models import Item, ImageIndex


class MarketSearchView(View):
    def get(self, request):

      
        # THIS CODE GET CATEGORY AND KEYWORK INPUT FROM THE USER
   
        query = request.GET.get("q", "").strip()
        category = request.GET.get("category", "").strip()

     
    
        
        items = list(Item.objects.all())


        # THIS IS THE CATEGORY FILTER (BUTTONS)
    
        if category:
            items = [item for item in items if item.category == category]

      
        # THIS IS SEARCHING BY KEYWORD DEPENDING ON USER INPUT
        
        if query:
            words = query.split()

            # -------- SEARCH MAIN DB ----------
            q = Q()
            for word in words:
                q |= Q(title__icontains=word)
                q |= Q(description__icontains=word)

            main_matches = list(Item.objects.filter(q))

            # -------- SEARCH INDEX DB ------------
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

      
        # REMOVE DUPLICATES
       
        seen = set()
        final_items = []

        for item in items:
            if item.id not in seen:
                final_items.append(item)
                seen.add(item.id)

        
        # SORT ITEMS By CATEGORY
       
        final_items.sort(key=lambda x: x.created_at, reverse=True)

        return render(request, "marketplace_searchitem.html", {
            "items": final_items,
            "query": query,
            "selected_category": category,
            "user": request.user
        })