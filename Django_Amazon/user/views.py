from .models import *
from .permission import *
from .serializers import *
from rest_framework import status, generics
from rest_framework.views import APIView
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
from rest_framework.permissions import IsAuthenticated
from django.http import Http404
from rest_framework.authentication import TokenAuthentication


# Create your views here.


class LightBulbViewset(APIView):
    authentication_classes = [TokenAuthentication]
    serializer_class = LightBulbSerializer
    permission_classes = (IsAuthenticated,)
    queryset = LightBulb.objects.all()

    def get(self, request, *args, **kwargs):
        query = LightBulb.objects.all()
        serializer = LightBulbSerializer(query, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        if self.request.user.is_superuser:
            serializer = LightBulbSerializer(data=self.request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response({"No access"}, status=status.HTTP_400_BAD_REQUEST)


class LightBulbDetailViewset(APIView):
    authentication_classes = [TokenAuthentication]
    serializer_class = LightBulbSerializer
    permission_classes = (IsAuthenticated,)
    queryset = LightBulb.objects.all()
    lookup_url_kwarg = "id"

    def get_object(self, id):
        try:
            return LightBulb.objects.get(id=id)
        except LightBulb.DoesNotExist:
            raise Http404

    def get(self, request, id, format=None):
        snippet = self.get_object(id)
        serializer = LightBulbSerializer(snippet)
        return Response(serializer.data)

    def put(self, request, id, format=None):
        light = self.get_object(id)
        if self.request.user.is_superuser:
            serializer = LightBulbSerializer(light, data=request.data)
            if serializer.is_valid(raise_exception=True):
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        elif Access.objects.filter(Light=light, user=self.request.user):
            serializer = LightBulbSerializer(light, data=request.data)
            if serializer.is_valid(raise_exception=True):
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response("No Access", status=status.HTTP_400_BAD_REQUEST)


class AccessViewsets(APIView):
    authentication_classes = [TokenAuthentication]
    serializer_class = AccessSerializer
    permission_classes = (IsAuthenticated,)
    queryset = Access.objects.all()

    def get(self, request, format=None):
        query = Access.objects.all()
        serializer = AccessSerializer(query, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        if self.request.user.is_superuser:
            serializer = AccessSerializer(data=self.request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response({"No access"}, status=status.HTTP_400_BAD_REQUEST)


class AccessDetailViewsets(APIView):
    authentication_classes = [TokenAuthentication]
    serializer_class = AccessSerializer
    permission_classes = (IsAuthenticated,)
    queryset = Access.objects.all()
    lookup_url_kwarg = "id"

    def get_object(self, id):
        try:
            return Access.objects.get(id=id)
        except Access.DoesNotExist:
            raise Http404

    def get(self, request, id, format=None):
        object = self.get_object(id)
        serializer = Access(object)
        return Response(serializer.data, status=status.HTTP_200_OK)
