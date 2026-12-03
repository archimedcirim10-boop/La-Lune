from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render
from django.urls import path


@login_required
def home(request):
    return render(request, "home.html", {"title": "Accueil"})


@login_required
def preview(request):
    rows = [("Exemple A", "25,00", "Soldé", "success"),
            ("Exemple B", "12,50", "Partiel", "warning"),
            ("Exemple C", "0,00", "Impayé", "danger"),
            ("Exemple D", "8,00", "Annulé", "neutral")]
    return render(request, "preview.html", {"title": "Aperçu des composants", "rows": rows,
                                            "options": ["Primaire", "Secondaire"]})


urlpatterns = [
    path("", home, name="home"),
    path("interne/apercu/", preview, name="preview"),
    path("connexion/", LoginView.as_view(template_name="login.html"), name="login"),
    path("deconnexion/", LogoutView.as_view(), name="logout"),
]
