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

from django.db import models
from django.contrib.auth.models import User

ITEM_CONDITION = [
    ("NEW", "New"),
    ("LIKE_NEW", "Like New"),
    ("GOOD", "Good"),
    ("FAIR", "Fair"),
]

CATEGORY_CHOICES = [
    ("BOOKS", "Books"),
    ("ELECTRONICS", "Electronics"),
    ("EQUIPMENT", "Equipment"),
]



# DEFAULT DATABASE

class Item(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    condition = models.CharField(max_length=50, choices=ITEM_CONDITION)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)

    image = models.ImageField(upload_to='items/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    is_on_hold = models.BooleanField(default=False)
    is_sold = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class Book(models.Model):
    item = models.OneToOneField(Item, on_delete=models.CASCADE, related_name="book")

    author = models.CharField(max_length=200)
    isbn = models.CharField(max_length=50)
    course = models.CharField(max_length=100, blank=True, null=True)
    edition = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return f"{self.item.title} (Book)"


# INDEX DATABASE

class ImageIndex(models.Model):
    item_id = models.PositiveIntegerField(db_index=True, unique=True)
    image_path = models.CharField(max_length=255, blank=True, null=True)
    search_text = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Index for Item {self.item_id}"

    class Meta:
        db_table = "marketplace_additem_imageindex"
        indexes = [
            models.Index(fields=["item_id"]),
        ]