from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    enrolled_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Student: {self.user.username}"

class InstructorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    expertise = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"Instructor: {self.user.username}"

class Course(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    instructor = models.ForeignKey(InstructorProfile, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

class Progress(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    progress_percent = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.student.user.username} - {self.course.title}: {self.progress_percent}%"

# Auto-create profile based on role
@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        if hasattr(instance, 'role') and instance.role == 'instructor':
            InstructorProfile.objects.create(user=instance)
        else:
            StudentProfile.objects.create(user=instance)

# Delete student progress when student profile deleted
@receiver(post_delete, sender=StudentProfile)
def delete_student_progress(sender, instance, **kwargs):
    Progress.objects.filter(student=instance).delete()
