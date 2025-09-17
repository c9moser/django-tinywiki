from django import forms 
from .models import Page,Image

class PageForm(forms.ModelForm):
    class Meta:
        model = Page
        fields = [
            'title',
            'slug',
            'status_data',
            'content_type_data',
            'content',
        ]
        
class PageAdminForm(forms.ModelForm):
    class Meta:
        model = Page
        fields = [
            'title',
            'author',
            'slug',
            'status_data',
            'content_type_data',
            'content',
        ]
        