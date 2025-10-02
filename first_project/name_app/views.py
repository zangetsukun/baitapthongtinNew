from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.views.generic import TemplateView, DetailView, ListView, UpdateView, CreateView, DeleteView
from django.urls import reverse_lazy
from name_app.models import *
from . import models


# Create your views here.
class IndexView(TemplateView):
    template_name = 'name_app/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['homes'] = Home.objects.all()
        context['title'] = 'Name App'
        return context


class BrowseView(ListView):
    model = models.Browse
    template_name = "name_app/browse.html"
    context_object_name = "accBrowse"

    def get_queryset(self):
        queryset = super().get_queryset()
        selected_category = self.request.GET.get('category')
        if selected_category:
            queryset = queryset.filter(category__name=selected_category)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = "Browse Games"
        context['categories'] = Category.objects.all()
        context['accBrowse2'] = Browse2.objects.all()
        return context


# 1. Category Details (DetailView + thêm context)
class CategoryDetailsView(DetailView):
    model = models.Browse
    template_name = "name_app/category_details.html"
    context_object_name = "browse"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        browse = self.object
        context["title"] = "Browse"
        context["browse_details_in_category"] = Browse_details.objects.filter(category=browse.category)
        return context


# 2. Profile
class ProfileView(TemplateView):
    template_name = "name_app/profile.html"


# 3. Streams
class StreamsView(TemplateView):
    template_name = "name_app/streams.html"


# 4. Details
class DetailsView(TemplateView):
    template_name = "name_app/details.html"


# List all games (Streams page)
class GameListView(ListView):
    model = Game
    template_name = "name_app/streams.html"
    context_object_name = "games"


# Detail of one game
class GameDetailView(DetailView):
    model = Game
    template_name = "name_app/game_detail.html"
    context_object_name = "game"


# Create new game
class GameCreateView(CreateView):
    model = Game
    fields = ["name", "description", "streamer", "viewers", "category", "img"]
    template_name = "name_app/game_form.html"
    success_url = reverse_lazy("name_app:streams")


# Update game
class GameUpdateView(UpdateView):
    model = Game
    fields = ["name", "description", "streamer", "viewers", "category", "img"]
    template_name = "name_app/game_form.html"
    success_url = reverse_lazy("name_app:streams")


# Delete game
class GameDeleteView(DeleteView):
    model = Game
    template_name = "name_app/game_confirm_delete.html"
    success_url = reverse_lazy("name_app:streams")


class BrowseListView(ListView):
    model = Game
    template_name = "name_app/browse.html"
    context_object_name = "games"


class GameDetailsView(ListView):
    model = GameDetails
    context_object_name = "games"
    template_name = "name_app/details.html"
