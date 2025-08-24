from .serializers import *
from rest_framework import generics
from .models import Users 
from .permissions import IsAdmin
from rest_framework.permissions import IsAuthenticated





class UserRegistrationView(generics.CreateAPIView):
    
    queryset = Users.objects.all()
    serializer_class = UserRegistrSerializer
   
class UserListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    queryset = Users.objects.all()
    serializer_class = UserSerializerNoId
  

class UserDetailedView(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Users.objects.all()
    serializer_class = UserSerializerWithId 
   

class UserUpdateView(generics.UpdateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Users.objects.all()
    serializer_class = UserSerializerNoId
  

class UserDeleteView(generics.DestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Users.objects.all()
    serializer_class = UserSerializerWithId
   




# class UserDetailView(generics.RetrieveAPIView):
#     queryset = Users.objects.all()
#     serializer_class = UserRegistrSerializer

# class UserUpdateView(generics.UpdateAPIView):
#     queryset = Users.objects.all()
#     serializer_class = UserRegistrSerializer
# class UserDeleteView(generics.DestroyAPIView):
#     queryset = Users.objects.all()
#     serializer_class = UserRegistrSerializer
