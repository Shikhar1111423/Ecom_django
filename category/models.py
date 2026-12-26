from django.db import models
from django.urls import reverse  #  turns route’s name into URL, keeps links correct even when URLs changes
# Create your models here.
class Category(models.Model): 
    category_name=models.CharField(max_length=50,unique=True) 
  #  slug=models.CharField(max_length=200,unique=True) , need to put the slug manually whereas with prepopulated dields(slugfield) that will be automated
    slug=models.SlugField(max_length=200,unique=True)  
    description=models.TextField(max_length=200,blank=True)
    cat_image=models.ImageField(upload_to='photos/categories',blank=True) #saves uploads in MEDIA_ROOT/photos/categories/
    
    class Meta:  # instructions printed at the top of the form
        verbose_name='category'
        verbose_name_plural='categories' 
        
    def get_url(self):  
        return reverse('products_by_category',args=[self.slug])   
    
    def __str__(self):
        return self.category_name
    
    
"""A plain Python class with no models.Model inheritance would just be an ordinary class, and Django would not create a database table for it:

python
class Category:          # plain Python class, no database table
    pass

class Category(models.Model):   # Django model, backed by a database table
    pass
"""

