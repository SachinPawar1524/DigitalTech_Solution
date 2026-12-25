from django.db import models
class Course(models.Model):
    title=models.CharField(max_length=160); slug=models.SlugField(unique=True); short_description=models.CharField(max_length=260)
    duration=models.CharField(max_length=80,default='3 Months'); mode=models.CharField(max_length=60,default='Offline / Online')
    fee=models.DecimalField(max_digits=10,decimal_places=2,default=0); image=models.ImageField(upload_to='courses/',blank=True,null=True); is_active=models.BooleanField(default=True)
    def __str__(self): return self.title
class Student(models.Model):
    full_name=models.CharField(max_length=140); email=models.EmailField(blank=True); phone=models.CharField(max_length=20); qualification=models.CharField(max_length=100,blank=True)
    enrolled_course=models.ForeignKey(Course,on_delete=models.SET_NULL,null=True,blank=True); admission_date=models.DateField(auto_now_add=True)
    fee_total=models.DecimalField(max_digits=10,decimal_places=2,default=0); fee_paid=models.DecimalField(max_digits=10,decimal_places=2,default=0); notes=models.TextField(blank=True)
    def __str__(self): return self.full_name
class AdmissionInquiry(models.Model):
    name=models.CharField(max_length=140); phone=models.CharField(max_length=20); email=models.EmailField(blank=True); course=models.ForeignKey(Course,on_delete=models.SET_NULL,null=True,blank=True)
    message=models.TextField(blank=True); created_at=models.DateTimeField(auto_now_add=True); is_contacted=models.BooleanField(default=False)
    class Meta: ordering=['-created_at']
    def __str__(self): return f'{self.name} - {self.phone}'
class AcademyInfo(models.Model):
    academy_name=models.CharField(max_length=180,default='DigitalTech Solution, Vita'); tagline=models.CharField(max_length=240,blank=True); address=models.TextField(blank=True)
    phone_primary=models.CharField(max_length=20,blank=True); phone_secondary=models.CharField(max_length=20,blank=True); email=models.EmailField(blank=True)
    def __str__(self): return self.academy_name
class Announcement(models.Model):
    title=models.CharField(max_length=180); body=models.TextField(); is_published=models.BooleanField(default=True); created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=['-created_at']
    def __str__(self): return self.title
