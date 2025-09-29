from django.db import models

class Course(models.Model):
    course_id = models.AutoField(primary_key=True)
    course_name = models.CharField(max_length=100)
    slug = models.CharField(max_length=100, null = False, unique = True)
    course_description = models.TextField()
    course_price = models.DecimalField(max_digits=10, decimal_places=2)
    course_image = models.ImageField(upload_to='files/course_image')
    active = models.BooleanField(default = False)
    date = models.DateTimeField( auto_now_add=True)
    resource = models.FileField(upload_to="files/resource")
    length = models.IntegerField(null = False)
    discount = models.IntegerField(null = False, default = 0)

    def __str__(self):
        return self.course_name
    
class CourseProperty(models.Model):
    course = models.ForeignKey(Course, null=False, on_delete=models.CASCADE)
    property_name = models.CharField(max_length=100, null=False)

    class Meta:
        abstract = True

class Tag(CourseProperty):
    pass
class Prerequisite(CourseProperty):
    pass
class Learning(CourseProperty):
    pass