from django.shortcuts import render, get_object_or_404, redirect
from .models import Article, Commentaire

def liste_articles(request):
    articles = Article.objects.all().order_by('-date_publication')
    return render(request, 'blog/liste.html', {'articles': articles})

def detail_article(request, slug):
    # Récupération de l'article
    article = get_object_or_404(Article, slug=slug)

    # Gestion du formulaire POST pour ajouter un commentaire
    if request.method == 'POST':
        auteur = request.POST.get('auteur')
        texte = request.POST.get('texte')
        if auteur and texte:
            Commentaire.objects.create(
                article=article,
                auteur=auteur,
                texte=texte
            )
            # Redirection pour éviter le re-POST si l'utilisateur rafraîchit
            return redirect('detail_article', slug=slug)

    # Récupérer tous les commentaires liés à l'article, triés du plus récent au plus ancien
    commentaires = article.commentaires.all().order_by('-date')

    context = {
        'article': article,
        'commentaires': commentaires
    }
    return render(request, 'blog/detail.html', context)
