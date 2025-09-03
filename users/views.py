from django.shortcuts import render
from rest_framework.decorators import api_view
from .serializers import ProfileSerializer
from rest_framework.response import Response
from .models import Profile
# Create your views here.



@api_view(['GET'])    #decorator
def all_profiles(request):
    profile = Profile.objects.all()
    serialized_profiles = ProfileSerializer(profile, many=True)
    return Response(serialized_profiles.data)
    #you cant return back raw data in django API you need to convert it to JSON data
    # the many=True serializer can only convert a data into JSON one at a time. since puting these condition, you tell the 
    # system that many data is comming in, so serialized one at a time.




