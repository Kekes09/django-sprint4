from django.contrib.auth.models import AnonymousUser
from django.http import HttpResponse
from django.shortcuts import render
from django.template.loader import render_to_string
from django.views.generic import TemplateView


class AboutView(TemplateView):
    template_name = 'pages/about.html'


class RulesView(TemplateView):
    template_name = 'pages/rules.html'


def csrf_failure(request, reason=''):
    user = getattr(request, 'user', AnonymousUser())
    context = {
        'user': user,
        'request': request,
    }
    html = render_to_string('pages/403csrf.html', context)
    return HttpResponse(html, status=403)


def page_not_found(request, exception=''):
    return render(request, 'pages/404.html', status=404)


def server_error(request):
    return render(request, 'pages/500.html', status=500)
