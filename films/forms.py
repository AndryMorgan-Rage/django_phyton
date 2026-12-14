from django import forms
from .models import Film, Note


class FilmForm(forms.ModelForm):
    class Meta:
        model = Film
        fields = ["title", "realisateur", "genre",
                  "annee_sortie", "bande_annonce"]

    def clean_annee_sortie(self):
        annee = self.cleaned_data["annee_sortie"]
        if annee < 1888 or annee > 2030:
            raise forms.ValidationError(
                "L'année doit être comprise entre 1888 et 2030."
            )
        return annee

    def clean_titre(self):
        titre = self.cleaned_data["title"]
        films = Film.objects.filter(titre__iexact=titre)
        if films.exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("Ce film existe déjà.")
        return titre

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["valeur"]
