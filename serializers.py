from rest_framework import serializers
from .models import Service, Lead, Feedback
class ServiceListSerializer(serializers.ModelSerializer):
    class Meta: model=Service; fields=('title','slug','summary','price_from','cadence','vat_included','is_featured','order','seo_title','seo_description')
class ServiceDetailSerializer(serializers.ModelSerializer):
    class Meta: model=Service; fields=('title','slug','summary','body','price_from','cadence','vat_included','is_featured','order','seo_title','seo_description')
class LeadSerializer(serializers.ModelSerializer):
    class Meta: model=Lead; fields=('name','email','phone','service_interest','source','message','consent','honeypot')
    def validate(self, attrs):
        if not attrs.get('consent'): raise serializers.ValidationError({'consent':'Consenso privacy obbligatorio.'})
        if attrs.get('honeypot'): raise serializers.ValidationError('Spam rilevato.')
        return attrs
class FeedbackSerializer(serializers.ModelSerializer):
    class Meta: model=Feedback; fields=('name','email','rating','message','consent','honeypot')
    def validate(self, attrs):
        if not attrs.get('consent'): raise serializers.ValidationError({'consent':'Consenso privacy obbligatorio.'})
        if attrs.get('honeypot'): raise serializers.ValidationError('Spam rilevato.')
        r=attrs.get('rating',5)
        if r<1 or r>5: raise serializers.ValidationError({'rating':'Il voto deve essere tra 1 e 5.'})
        return attrs
