from django.shortcuts import render, get_object_or_404

from django.views.generic import ListView, DetailView
from .models import Project, Category


class ProjectListView(ListView):
    model = Project
    template_name = 'project_list.html'
    context_object_name = 'projects'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['featured_projects'] = Project.objects.filter(is_featured=True)[:3]
        return context


class ProjectDetailView(DetailView):
    model = Project
    template_name = 'project_detail.html'
    context_object_name = 'project'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['related_projects'] = Project.objects.filter(
            categories__in=self.object.categories.all()
        ).exclude(id=self.object.id).distinct()[:3]
        return context


def category_projects(request, slug):
    category = get_object_or_404(Category, slug=slug)
    projects = Project.objects.filter(categories=category)
    return render(request, 'projects/category_projects.html', {
        'category': category,
        'projects': projects,
        'categories': Category.objects.all(),
    })


def about_view(request):
    return render(request, 'about.html')