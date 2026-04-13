from django.shortcuts import render, redirect
from django.contrib.auth import logout


def logout_view(request):
    logout(request)
    return redirect('login')   # redirects to login page

def accueil(request):
    nb_visites = request.session.get('visites', 0) + 1
    request.session['visites'] = nb_visites

    return render(request, 'accueil.html', {
        'visites': nb_visites
    })