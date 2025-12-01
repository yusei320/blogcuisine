from django.db import models
from django.utils import timezone
from django.utils.text import slugify

# Model Categorie
class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nom)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nom


# Model Article
class Article(models.Model):
    titre = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE, null=True)
    contenu = models.TextField()
    date_publication = models.DateTimeField(default=timezone.now)
    image = models.ImageField(upload_to='articles/', blank=True, null=True) 

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titre)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titre


# commentaire
class Commentaire(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='commentaires')
    auteur = models.CharField(max_length=100)
    texte = models.TextField()
    date = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Commentaire de {self.auteur} sur {self.article.titre}"

