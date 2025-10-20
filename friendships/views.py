from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Friendship

# Create your views here.

@login_required
def send_friend_request(request, user_id):
    to_user = get_object_or_404(User, id=user_id)
    if to_user != request.user:
        friendship, created = Friendship.objects.get_or_create(
            from_user=request.user,
            to_user=to_user
        )
        if created:
            messages.success(request, f'Demande d\'ami envoyée à {to_user.username}')
        else:
            messages.info(request, f'Demande déjà envoyée à {to_user.username}')
    return redirect('friends-list')

@login_required
def accept_friend_request(request, request_id):
    friend_request = get_object_or_404(Friendship, id=request_id, to_user=request.user)
    friend_request.accept()
    messages.success(request, f'Vous êtes maintenant ami avec {friend_request.from_user.username}')
    return redirect('friend-requests')

@login_required
def reject_friend_request(request, request_id):
    friend_request = get_object_or_404(Friendship, id=request_id, to_user=request.user)
    friend_request.reject()
    messages.info(request, f'Demande de {friend_request.from_user.username} rejetée')
    return redirect('friend-requests')

@login_required
def friend_requests(request):
    requests = Friendship.objects.filter(to_user=request.user, status='pending')
    return render(request, 'friendships/friend_requests.html', {'requests': requests})

@login_required
def friends_list(request):
    # Obtenir les amis (statut accepté)
    friendships = Friendship.objects.filter(from_user=request.user, status='accepted')
    friends = [f.to_user for f in friendships]
    return render(request, 'friendships/friends_list.html', {'friends': friends})