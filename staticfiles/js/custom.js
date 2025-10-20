// Fonction pour gérer les likes
function setupLikeButtons() {
    document.querySelectorAll('.like-btn').forEach(button => {
        button.addEventListener('click', function() {
            const postId = this.getAttribute('data-post-id');
            const commentId = this.getAttribute('data-comment-id');
            const likeCountElement = this.querySelector('.like-count');
            
            let url;
            if (postId) {
                url = `/posts/post/${postId}/like/`;
            } else if (commentId) {
                // Note: Pour les commentaires, vous devrez implémenter l'URL correspondante
                url = `/comments/comment/${commentId}/like/`;
            }
            
            if (url) {
                fetch(url, {
                    method: 'POST',
                    headers: {
                        'X-CSRFToken': getCookie('csrftoken'),
                        'X-Requested-With': 'XMLHttpRequest'
                    }
                })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        likeCountElement.textContent = data.count;
                        if (data.liked) {
                            this.classList.add('active');
                        } else {
                            this.classList.remove('active');
                        }
                    }
                })
                .catch(error => {
                    console.error('Erreur lors du like:', error);
                });
            }
        });
    });
}

// Fonction pour obtenir un cookie
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Initialisation lorsque le DOM est chargé
document.addEventListener('DOMContentLoaded', function() {
    setupLikeButtons();
});

// Gestion des notifications (à implémenter selon vos besoins)
function showNotification(message, type = 'info') {
    // Création de l'élément de notification
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    notification.style.top = '20px';
    notification.style.right = '20px';
    notification.style.zIndex = '9999';
    notification.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    // Ajout au body
    document.body.appendChild(notification);
    
    // Suppression automatique après 5 secondes
    setTimeout(() => {
        if (notification.parentNode) {
            notification.parentNode.removeChild(notification);
        }
    }, 5000);
}