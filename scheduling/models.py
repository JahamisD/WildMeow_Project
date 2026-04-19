from django.db import models

class Department(models.Model):
    department_id = models.AutoField(primary_key=True)
    department_name = models.CharField(max_length=100)
    department_head = models.CharField(max_length=100)
    contact_no = models.CharField(max_length=20)
    office_location = models.CharField(max_length=100)
    contact_email = models.EmailField()

    def __str__(self):
        return self.department_name


class Course(models.Model):
    course_id = models.AutoField(primary_key=True)
    course_code = models.CharField(max_length=20)
    course_name = models.CharField(max_length=100)
    year_level = models.IntegerField()
    semester_offered = models.CharField(max_length=20)

    def __str__(self):
        return self.course_name


class AssignedCourse(models.Model):  # junction table
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    date_hired = models.DateField()
    position = models.CharField(max_length=100)
    schedule = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.department} - {self.course}"