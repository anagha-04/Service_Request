from django.shortcuts import render
from rest_framework.views import APIView
from userapi.models import*
from userapi.serializers import*
from django.shortcuts import get_object_or_404
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.authentication import BasicAuthentication,TokenAuthentication
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework import status

# Create your views here
class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self,request):

        user_serializer = UserregistrationSerializer(data = request.data)

        if user_serializer.is_valid():

            user = user_serializer.save()

            return Response(user_serializer.data,status=status.HTTP_201_CREATED)
        
        return Response(user_serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class LoginView(APIView):

    authentication_classes =[BasicAuthentication]

    permission_classes = [IsAuthenticated]

    def post(self,request):

        user = request.user

        token,created = Token.objects.get_or_create(user=user)

        return Response({"message":"login success","token":token.key},status=status.HTTP_200_OK)

       
    

class seviceAddListView(APIView):

    permission_classes = [IsAuthenticated]

    authentication_classes = [TokenAuthentication]

    def post(self,request):

        serializer = ServiceSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save(user = request.user)

            return  Response(serializer.data,status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def get(self,request):

        data = ServiceRequestModel.objects.filter(user= request.user)

        serializer = ServiceSerializer(data,many = True)

        return Response(serializer.data,status=status.HTTP_200_OK)
    
class ServiceretriveupdatedeleteView(APIView):

    authentication_classes = [TokenAuthentication]

    permission_classes =[IsAuthenticated]

    def get(self,request,**kwargs):

        id = kwargs.get('pk')

        service =get_object_or_404(ServiceRequestModel,id=id,user = request.user)

        serializer = ServiceSerializer(service,many = False)

        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def put(self,request,**kwargs):

        id = kwargs.get('pk')

        service = get_object_or_404(ServiceRequestModel,id=id,user=request.user)

        serializer = ServiceSerializer(service,data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data,status=status.HTTP_200_OK)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,**kwargs):

        id= kwargs.get('pk')

        service = get_object_or_404(ServiceRequestModel,id=id)

        service.delete()

        return Response({"message":"service request deleted"},status=status.HTTP_200_OK)