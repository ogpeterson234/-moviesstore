from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie, Review
def index(request):
    movies = Movie.objects.all()  # ✅ only pull from DB
    context = {
        "template_data": {
            "title": "Movies",
            "movies": movies
        }
    }
    return render(request, "movies/index.html", context)

@login_required
def create_review(request, id):
    """
    Handle posting a new review for a movie.
    """
    movie = get_object_or_404(Movie, id=id)

    if request.method == "POST":
        comment_text = request.POST.get('comment', '').strip()
        if comment_text:
            Review.objects.create(
                movie=movie,
                user=request.user,
                comment=comment_text
            )
    return redirect('movies:show', id=movie.id)


def index(request):
 search_term = request.GET.get('search')
 if search_term:
     movies =Movie.objects.filter(name__icontains=search_term)
 else:movies = Movie.objects.all()
 template_data = {}
 template_data['title'] = 'Movies'
 template_data['movies'] = movies
 return render(request, 'movies/index.html',
 {'template_data': template_data})


def show(request, id):
    """
    Show movie details and its reviews.
    """
    movie = get_object_or_404(Movie, id=id)
    reviews = movie.review_set.all().order_by('-date')  # newest first

    context = {
        'movie': movie,
        'reviews': reviews,
        'title': movie.name
    }
    return render(request, 'movies/show.html', context)


@login_required
def edit_review(request, id, review_id):
    movie = get_object_or_404(Movie, id=id)
    review = get_object_or_404(Review, id=review_id, movie=movie)

    # Ensure only the review author can edit
    if request.user != review.user:
        return redirect('movies:show', id=id)

    if request.method == 'POST':
        comment = request.POST.get('comment', '').strip()
        if comment:
            review.comment = comment
            review.save()
        return redirect('movies:show', id=id)

    # GET request: render edit form
    return render(request, 'movies/edit_review.html', {
        'movie': movie,
        'review': review
    })


@login_required
def delete_review(request, id, review_id):
    # Only allow deletion by the user who wrote the review
    review = get_object_or_404(Review, id=review_id, user=request.user)
    review.delete()
    return redirect('movies:show', id=id)

