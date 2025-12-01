from django.contrib import admin
from .models import Article, Categorie , Commentaire

admin.site.register(Categorie)
admin.site.register(Article)
admin.site.register(Commentaire)