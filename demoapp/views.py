from django.shortcuts import render
from .models import Menu
from .forms import BookingForm
from django.contrib import messages

# Create your views here.
 

#def index(request): 
    #path=request.path
    #response=HttpResponse('This works121!')
    #return HttpResponse(path,content_type='text/html',charset='utf-8')
    #return response
#def menu(request, dish):
#3items = {
        #'pasta': 'Italian dish with tomato sauce and cheese',
        #'sushi': 'Japanese dish with rice and raw fish',
        #'tacos': 'Mexican dish with tortilla and meat',
        #'burger': 'American dish with beef patty and bun'
    #}

    #description = items.get(dish, "Sorry, this dish is not available.")
    #return HttpResponse(f"<h2>{dish}</h2> {description}")

#def form_view(request):
    #form=LogForm
    #if request.method=='POST':
        #form=LogForm(request.POST)
        #if form.is_valid():
            #form.save()
    #context={'form':form}
    #return render(request,"home.html",context)


#def about(request):
    #about_content={"about":"This is a demo project to showcase Django features."}
    #return render(request,'about.html',about_content)

#def menu(request):
    #newmenu={
        #'mains':[
            #{'name':'Pasta','price':"12.99"},
            #{'name':'Sushi','price':"15.99"},
            #{'name':'Tacos','price':"9.99"},
            #{'name':'Burger','price':"11.99"}
        #]
    #}
    #return render(request,'menu.html',newmenu)

#def menu_by_id(request):
    #newmenu=Menu.objects.all()
    #newmenu_dict={"menu",newmenu}
    #return render(request,'menu_cards.html',newmenu_dict)
def home(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

#def menu(request):
    #return render(request,'menu.html')

#def book(request):
    #return render(request,'book.html')

def menu(request):
    menu_data=Menu.objects.all()
    main_data={'menu':menu_data}
    return render(request,'menu.html',{"menu":main_data})


def display_menu_item(request, pk=None): 
    if pk: 
        menu_item = Menu.objects.get(pk=pk) 
    else: 
        menu_item = "" 
    return render(request, 'menu_item.html', {"menu_item": menu_item}) 
def book(request):
    form = BookingForm()
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your reservation was submitted successfully!")
    context = {'form':form}
    return render(request, 'book.html', context)