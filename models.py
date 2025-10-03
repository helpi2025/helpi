from django.db import models
class Service(models.Model):
    title=models.CharField('Titolo',max_length=120)
    slug=models.SlugField('Slug',unique=True)
    summary=models.TextField('Sommario',blank=True)
    body=models.TextField('Contenuto (HTML/Markdown)',blank=True)
    price_from=models.DecimalField('Prezzo da',max_digits=10,decimal_places=2,null=True,blank=True)
    cadence=models.CharField('Cadenza',max_length=16,choices=[('monthly','Mensile'),('annual','Annuale')],blank=True)
    vat_included=models.BooleanField('IVA inclusa?',default=False)
    is_featured=models.BooleanField('In evidenza?',default=False)
    order=models.IntegerField('Ordine',default=0)
    seo_title=models.CharField('SEO Title',max_length=150,blank=True)
    seo_description=models.CharField('SEO Description',max_length=160,blank=True)
    published=models.BooleanField('Pubblicato',default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=['order','title']; verbose_name='Servizio'; verbose_name_plural='Servizi'
    def __str__(self): return self.title
class Lead(models.Model):
    name=models.CharField('Nome',max_length=120)
    email=models.EmailField('Email')
    phone=models.CharField('Telefono',max_length=40,blank=True)
    service_interest=models.CharField('Servizio di interesse',max_length=120,blank=True)
    source=models.CharField('Sorgente',max_length=60,blank=True)
    message=models.TextField('Messaggio',blank=True)
    consent=models.BooleanField('Consenso privacy',default=False)
    honeypot=models.CharField('HP',max_length=120,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=['-created_at']; verbose_name='Lead'; verbose_name_plural='Leads'
    def __str__(self): return f"{self.name} <{self.email}>"
class Feedback(models.Model):
    name=models.CharField('Nome',max_length=120)
    email=models.EmailField('Email',blank=True)
    rating=models.PositiveSmallIntegerField('Voto (1-5)',default=5)
    message=models.TextField('Messaggio')
    published=models.BooleanField('Pubblicato',default=False)
    consent=models.BooleanField('Consenso privacy',default=False)
    honeypot=models.CharField('HP',max_length=120,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=['-created_at']; verbose_name='Feedback'; verbose_name_plural='Feedback'
    def __str__(self): return f"Feedback di {self.name} ({self.rating}/5)"
