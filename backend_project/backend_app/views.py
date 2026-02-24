from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
contxt={"name":"Saif uddin","year":1}
def landingpage(req):
    return render(req,'index.html',contxt)

def contactpage(req):
    return HttpResponse("you can contact us on email:saifu8nwork@gmail.com")

