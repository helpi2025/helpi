from django.urls import path
from .views import ServiceListView, ServiceDetailView, LeadCreateView, FeedbackCreateView
urlpatterns=[
  path('services/',ServiceListView.as_view(),name='service-list'),
  path('services/<slug:slug>/',ServiceDetailView.as_view(),name='service-detail'),
  path('lead/',LeadCreateView.as_view(),name='lead-create'),
  path('feedback/',FeedbackCreateView.as_view(),name='feedback-create'),
]
