from django.shortcuts import render
from django.http import JsonResponse
from  .models import Movie
from rest_framework import generics
from .serializers import MovieSerializer  


# def movie_list(request):
#     movie = Movie.objects.all()

#     data = {
#         'Movies' : list (movie.values())
#     }

#     return JsonResponse(data)

class MovieListView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

class MovieDetailView(generics.RetrieveAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

class MovieCreateView(generics.CreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

class MovieUpdateView(generics.UpdateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

class MovieDeleteView(generics.DestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
