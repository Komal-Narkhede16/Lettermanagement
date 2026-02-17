from django.db import models


"""class incoming(models.Model):
        dateL = models.DateField()
        particular = models.CharField(max_length=500)
        address = models.CharField(max_length=500)
        action = models.CharField(max_length=500)
        remark = models.CharField(max_length=500)"""

# models.py

from django.db import models

"""class incoming(models.Model):
    dateL = models.DateField()
    particular = models.CharField(max_length=500)
    address = models.CharField(max_length=500)
    action = models.CharField(max_length=500)
    remark = models.CharField(max_length=500)"""

# models.py

# models.py

from django.db import models
from django.conf import settings

class incoming(models.Model):
    dateL = models.DateField()
    particular = models.CharField(max_length=500)
    address = models.CharField(max_length=500)
    action = models.CharField(max_length=500)
    remark = models.CharField(max_length=500)

    
"""
class IncomingHistory(models.Model):
    original_id = models.IntegerField()
    dateL = models.DateField()
    particular = models.CharField(max_length=500)
    address = models.CharField(max_length=500)
    action = models.CharField(max_length=500)
    remark = models.CharField(max_length=500)
    changed_at = models.DateTimeField(auto_now_add=True)
    change_type = models.CharField(max_length=10)  # 'EDIT' or 'DELETE'
"""

from django.db import models

class IncomingHistory(models.Model):
    original_id = models.IntegerField()
    dateL = models.DateField()
    particular = models.CharField(max_length=500)
    address = models.CharField(max_length=500)
    action = models.CharField(max_length=500)
    remark = models.CharField(max_length=500)
    changed_at = models.DateTimeField(auto_now_add=True)
    change_type = models.CharField(max_length=10)  # 'EDIT' or 'DELETE'
    username = models.CharField(max_length=150,default='null')

class outgoing(models.Model):
        dateO = models.DateField()
        particularO = models.CharField(max_length=100)
        sender = models.CharField(max_length=500)
        location = models.CharField(max_length=500)
        remarkO = models.CharField(max_length=500)


# models.py
"""
class ArchivedOutgoing(models.Model):
    original_id = models.IntegerField()
    dateO = models.DateField()
    particularO = models.CharField(max_length=100)
    sender = models.CharField(max_length=500)
    location = models.CharField(max_length=500)
    remarkO = models.CharField(max_length=500)
    action_type = models.CharField(max_length=10)  
    action_date = models.DateTimeField(auto_now_add=True)

"""

class ArchivedOutgoing(models.Model):
    original_id = models.IntegerField()
    dateO = models.DateField()
    particularO = models.CharField(max_length=100)
    sender = models.CharField(max_length=500)
    location = models.CharField(max_length=500)
    remarkO = models.CharField(max_length=500)
    action_type = models.CharField(max_length=10)  # 'edited' or 'deleted'
    action_date = models.DateTimeField(auto_now_add=True)
    performed_by = models.CharField(max_length=255,default='null')  # ✅ Who performed the ac






class Student(models.Model):
    student_name = models.CharField(max_length=255)

    def __str__(self):
        return self.student_name



class StudentCourse(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    student_course = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.student.student_name} - {self.student_course}"






"""class CustomUser(models.Model):
    username = models.CharField(max_length=255, unique=True)
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.username"""

"""from django.db import models

class CustomUser(models.Model):
    username = models.CharField(max_length=255, unique=True)
    password = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)  # <-- new field for soft delete

    def __str__(self):
        return self.username"""
from django.db import models
from django.contrib.auth.hashers import make_password, check_password  # Import password hashers

class CustomUser(models.Model):
    username = models.CharField(max_length=255, unique=True)
    password = models.CharField(max_length=255)  # Store the hashed password
    is_active = models.BooleanField(default=True)  # Optional soft delete field

    def set_password(self, raw_password):
        """Hashes the password before saving"""
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        """Verifies the password using the hashed password"""
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.username


    
from django.db import models

class User(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username


    