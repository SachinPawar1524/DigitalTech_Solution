from django.contrib import admin
from .models import Course, Student, AdmissionInquiry, AcademyInfo, Announcement
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display=('title','duration','mode','fee','is_active'); list_filter=('is_active','mode'); search_fields=('title',); prepopulated_fields={'slug':('title',)}
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display=('full_name','phone','enrolled_course','admission_date','fee_total','fee_paid'); search_fields=('full_name','phone','email')
@admin.register(AdmissionInquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display=('name','phone','course','created_at','is_contacted'); list_filter=('is_contacted','created_at'); search_fields=('name','phone','email')
admin.site.register(AcademyInfo); admin.site.register(Announcement)
admin.site.site_header='DigitalTech Solution Administration'; admin.site.site_title='DTS Admin'
