from django.shortcuts import render
from django.views import generic

class IndexView(generic.TemplateView):
    template_name = 'base_website.html'

index = IndexView.as_view()
