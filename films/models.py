from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

# Create your models here.

class Film(models.Model):
    title = models.CharField(max_length=100)
    realisateur = models.CharField(max_length=100)
    genre = models.CharField(max_length=50)
    annee_sortie = models.IntegerField()
    bande_annonce = models.URLField(blank=True, default="")
    approuve =models.BooleanField(default=False)
    cree_le = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Note(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE,related_name="notes")
    utilisateur=models.ForeignKey(User, on_delete=models.CASCADE)
    valeur = models.IntegerField(validators=[MinValueValidator(1),MaxValueValidator(5) ])
    cree_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['film','utilisateur'], name='une_note_par_utilisateur')]

    def __str__(self):
        return f"{self.utilisateur} : {self.film} ({self.valeur}/5)"

