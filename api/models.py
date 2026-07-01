from django.db import models

class Student(models.Model):
    """Simple Student Model - Only 5 Fields"""
    
    COURSE_CHOICES = [
        ('CS', 'Computer Science'),
        ('DS', 'Data Science'),
        ('AI', 'Artificial Intelligence & ML'),
        ('IT', 'Information Technology'),
        ('EC', 'Electronics & Communication'),
        ('ME', 'Mechanical Engineering'),
        ('CE', 'Civil Engineering'),
        ('BCA', 'BCA'),
        ('MCA', 'MCA'),
        ('MBA', 'MBA'),
        ('OTHER', 'Other'),
    ]
    
    # Only 5 Required Fields
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    roll_no = models.CharField(max_length=20, unique=True)
    course = models.CharField(max_length=20, choices=COURSE_CHOICES, default='CS')
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.roll_no})"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    class Meta:
        ordering = ['id']
        verbose_name = 'Student'
        verbose_name_plural = 'Students'