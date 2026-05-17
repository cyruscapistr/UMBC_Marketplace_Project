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

from django import forms
from .models import Item, Book, ITEM_CONDITION, CATEGORY_CHOICES


class CustomItemCreationForm(forms.ModelForm):

    author = forms.CharField(required=False)
    isbn = forms.CharField(required=False)
    course = forms.CharField(required=False)
    edition = forms.CharField(required=False)

    class Meta:
        model = Item
        fields = [
            "title",
            "description",
            "price",
            "condition",
            "category",
            "image",
        ]

        error_messages = {
            "title": {"required": "Title is required"},
            "description": {"required": "Description is required"},
            "price": {"required": "Price is required"},
            "condition": {"required": "Please select a condition"},
            "category": {"required": "Please select a category"},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        placeholders = {
            "title": "Item Title",
            "description": "Description",
            "price": "Price ($)",
            "author": "Author",
            "isbn": "ISBN",
            "course": "Course (e.g. CMSC 331)",
            "edition": "Edition",
        }

        for name, field in self.fields.items():
            field.widget.attrs["class"] = "form-input"

            # Placeholders for Inputs
            if name in placeholders:
                field.widget.attrs["placeholder"] = placeholders[name]

            # SELECT (Placeholder Support)
            if name == "category":
                field.choices = [("", "- Select Category -")] + list(CATEGORY_CHOICES)

            if name == "condition":
                field.choices = [("", "- Select Condition -")] + list(ITEM_CONDITION)

    def clean(self):
        cleaned_data = super().clean()
        category = cleaned_data.get("category")

        if category == "BOOKS":
            if not cleaned_data.get("author"):
                self.add_error("author", "Author is required for books")
            if not cleaned_data.get("isbn"):
                self.add_error("isbn", "ISBN is required for books")

        return cleaned_data

    def save(self, commit=True, user=None):
        item = super().save(commit=False)

        if user:
            item.user = user

        if commit:
            item.save()

            if item.category == "BOOKS":

                #Replaced previous code to support editting existing objects in database
                book, created = Book.objects.get_or_create(item=item)

                book.author = self.cleaned_data.get("author")
                book.isbn = self.cleaned_data.get("isbn")
                book.course = self.cleaned_data.get("course")
                book.edition = self.cleaned_data.get("edition")

                book.save()
                ''' The oode below will create book if item category is books
                Book.objects.create(
                    item=item,
                    author=self.cleaned_data.get("author"),
                    isbn=self.cleaned_data.get("isbn"),
                    course=self.cleaned_data.get("course"),
                    edition=self.cleaned_data.get("edition"),
                )
                '''

        return item