from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Avg, Count
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import FilmForm, NoteForm
from .models import Film, Note


def liste_film(request):
    films = Film.objects.order_by("annee_sortie")
    return render(request, "films/films.html", {"films": films})


def films_par_genre(request, genre):
    films = Film.objects.filter(approuve=True, genre=genre)
    return render(request, "films/liste.html", {"films": films, "titre": genre})


def films_par_realisateur(request, nom):
    films = Film.objects.filter(approuve=True, realisateur=nom)
    return render(request, "films/liste.html", {"films": films, "titre": nom})


def detail_film(request, film_id):
    film = get_object_or_404(Film, id=film_id, approuve=True)
    stats = film.notes.aggregate(moyenne=Avg("valeur"), nb=Count("id"))

    ma_note = None
    if request.user.is_authenticated:
        ma_note = film.notes.filter(utilisateur=request.user).first()

    return render(request, "films/detail.html", {
        "film": film,
        "stats": stats,
        "ma_note": ma_note,
        "form": NoteForm(instance=ma_note),
    })


@login_required
def proposer_film(request):
    if request.method == "POST":
        form = FilmForm(request.POST)
        if form.is_valid():
            film = form.save(commit=False)
            film.approuve = False
            film.save()
            return redirect("liste")
    else:
        form = FilmForm()
    return render(request, "films/proposer.html", {"form": form})


def inscription(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # connecte directement le nouvel utilisateur
            return redirect("liste")
    else:
        form = UserCreationForm()
    return render(request, "registration/inscription.html", {"form": form})


@login_required
@require_POST
def noter_film(request, film_id):
    film = get_object_or_404(Film, id=film_id, approuve=True)
    form = NoteForm(request.POST)

    if form.is_valid():
        Note.objects.update_or_create(
            film=film,
            utilisateur=request.user,
            defaults={"valeur": form.cleaned_data["valeur"]},
        )
        messages.success(request, "Votre note a été enregistrée.")
    else:
        messages.error(request, "Note invalide : choisissez une valeur entre 1 et 5.")

    return redirect("detail_film", film_id=film.id)


def classement(request):
    films = (Film.objects.filter(approuve=True)
             .annotate(moyenne=Avg("notes__valeur"), nb=Count("notes"))
             .filter(nb_note__gt=0) #superieur a 0
             .order_by("-moyenne", "-nb"))
    return render(request, "films/classement.html", {"films": films})
