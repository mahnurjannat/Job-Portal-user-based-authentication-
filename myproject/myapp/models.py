from django.db import models
from django.contrib.auth.models import AbstractUser

class JobModel(AbstractUser):
    USER_TYPE=[
        ('job_seeker','Job_Seeker'),
        ('recruiter','Recruiter')
    ]

    full_name=models.CharField(max_length=100,null=True)
    user_type=models.CharField(choices=USER_TYPE,null=True)

    def __str__(self):
        return f'{self.full_name}-{self.user_type}'
