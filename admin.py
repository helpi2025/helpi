from django.contrib import admin
from .models import Service, Lead, Feedback
def export_as_csv(modeladmin, request, queryset):
    import csv
    from django.http import HttpResponse
    meta=modeladmin.model._meta
    response=HttpResponse(content_type='text/csv')
    response['Content-Disposition']=f'attachment; filename={meta.model_name}.csv'
    writer=csv.writer(response)
    fields=[f.name for f in meta.fields]
    writer.writerow(fields)
    for obj in queryset:
        row=[getattr(obj,f) for f in fields]
        writer.writerow(row)
    return response
export_as_csv.short_description='Esporta CSV selezionati'
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display=('title','price_from','cadence','is_featured','published','order','updated_at')
    list_editable=('is_featured','published','order')
    search_fields=('title','summary','seo_title','seo_description')
    prepopulated_fields={'slug':('title',)}
    fieldsets=(('Contenuto',{'fields':('title','slug','summary','body')}),
               ('Prezzo',{'fields':('price_from','cadence','vat_included')}),
               ('SEO',{'fields':('seo_title','seo_description')}),
               ('Stato',{'fields':('is_featured','published','order')}),
               ('Date',{'fields':('created_at','updated_at'),'classes':('collapse',)}))
    readonly_fields=('created_at','updated_at')
    actions=[export_as_csv]
@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display=('created_at','name','email','phone','service_interest','source','consent')
    list_filter=('source','consent','created_at')
    search_fields=('name','email','message','service_interest')
    readonly_fields=('created_at',)
    actions=[export_as_csv]
@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display=('created_at','name','rating','published','consent')
    list_editable=('published',)
    list_filter=('rating','published','consent','created_at')
    search_fields=('name','email','message')
    readonly_fields=('created_at',)
    actions=[export_as_csv]
