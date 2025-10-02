from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=255, unique = True)
    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=255, unique = True)
    description = models.TextField()
    price = models.FloatField()
    def __str__(self):
        return f"Title: {self.title} - Price: {self.price} - Category: {self.category}"

class Browse(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=255, unique = True)
    title = models.CharField(max_length=255, unique = True)
    description = models.TextField(unique = True)
    content = models.TextField(unique = True)
    img = models.CharField(max_length=255, unique=True, blank = True, null = True)
    def __str__(self):
        return self.name

class Browse2(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=255, unique=True)
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField(unique=True)
    content = models.TextField(unique=True)
    img = models.CharField(max_length=255, unique=True, blank=True, null=True)
    def __str__(self):
        return self.name

class Browse_details(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=255, unique=True)
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField(unique=True)
    content = models.TextField(unique=True)
    img = models.CharField(max_length=255, unique=True, blank=True, null=True)
    def __str__(self):
        return self.name
class Game(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    img = models.ImageField(upload_to='games/')  # ảnh đại diện game

    def __str__(self):
        return self.name


class Minecraft(models.Model):
    img1 = models.CharField(max_length=255, unique=True, blank=True, null=True)
    img2 = models.CharField(max_length=255, unique=True, blank=True, null=True)
    img3 = models.CharField(max_length=255, unique=True, blank=True, null=True)

    def __str__(self):
        return f"{self.img1 or 'No image'}"  # Hoặc bạn có thể hiển thị nhiều trường

class Details(models.Model):
    name = models.CharField(max_length=255, unique = True)
    description = models.TextField(unique = True)
    image = models.TextField(unique = True)
    def __str__(self):
        return self.name

class Game(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    img = models.CharField(max_length=255, unique=True, blank=True, null=True)
    streamer = models.CharField(max_length=200, null=True, blank=True)
    viewers = models.IntegerField(default=0)
    category = models.CharField(max_length=200, null=True, blank=True)

    def __str__(self):
        return f"{self.name} - {self.streamer}"

class GameDetails(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=255, unique=True)
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField(unique=True)
    content = models.TextField(unique=True)
    img = models.CharField(max_length=255, unique=True, blank=True, null=True)
    def __str__(self):
        return self.name

class Home(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=255, unique=True)
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField(unique=True)
    content = models.TextField(unique=True)
    img = models.CharField(max_length=255, unique=True, blank=True, null=True)
    def __str__(self):
        return self.name