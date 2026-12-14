from django.urls import path
from . import views

urlpatterns = [
    path("", views.liste_film, name="liste"),
    path("films/<int:film_id>/", views.detail_film, name="detail_film"),
    path("films/<int:film_id>/noter/", views.noter_film, name="noter"),
    path("genre/<str:genre>/", views.films_par_genre, name="genre"),
    path("realisateur/<str:nom>/", views.films_par_realisateur, name="realisateur"),
    path("proposer/", views.proposer_film, name="proposer"),
    path("inscription/", views.inscription, name="inscription"),
    path("classement/", views.classement, name="classement"),
]