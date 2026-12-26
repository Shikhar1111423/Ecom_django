
from .models import Category
def menu_links(request): # function that takes request as an argument and return the dictionary of data as context
    links = Category.objects.all()  # brings all the category list and store 
    return dict(links=links)