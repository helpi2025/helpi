from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
import os, requests
from .models import Service
from .serializers import ServiceListSerializer, ServiceDetailSerializer, LeadSerializer, FeedbackSerializer
def _check_recaptcha(request):
    secret=os.getenv('RECAPTCHA_SECRET','')
    if not secret: return True
    token=(request.data or {}).get('recaptcha')
    if not token: return False
    try:
        r=requests.post('https://www.google.com/recaptcha/api/siteverify',data={'secret':secret,'response':token},timeout=5)
        data=r.json(); return bool(data.get('success'))
    except Exception:
        return False
class ServiceListView(APIView):
    def get(self,request):
        from .models import Service
        qs=Service.objects.filter(published=True).order_by('order','title')
        return Response(ServiceListSerializer(qs,many=True).data)
class ServiceDetailView(APIView):
    def get(self,request,slug):
        from .models import Service
        obj=get_object_or_404(Service,slug=slug,published=True)
        return Response(ServiceDetailSerializer(obj).data)
class LeadCreateView(APIView):
    def post(self,request):
        if not _check_recaptcha(request): return Response({'recaptcha':'Verifica fallita.'},status=status.HTTP_400_BAD_REQUEST)
        s=LeadSerializer(data=request.data)
        if s.is_valid(): s.save(); return Response({'ok':True},status=status.HTTP_201_CREATED)
        return Response(s.errors,status=status.HTTP_400_BAD_REQUEST)
class FeedbackCreateView(APIView):
    def post(self,request):
        if not _check_recaptcha(request): return Response({'recaptcha':'Verifica fallita.'},status=status.HTTP_400_BAD_REQUEST)
        s=FeedbackSerializer(data=request.data)
        if s.is_valid(): s.save(); return Response({'ok':True},status=status.HTTP_201_CREATED)
        return Response(s.errors,status=status.HTTP_400_BAD_REQUEST)
