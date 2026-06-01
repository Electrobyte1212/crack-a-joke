from django.shortcuts import render
import requests
# Create your views here.
def home(request):
    jokes=[]
    if request.method=='POST':
       url = "https://icanhazdadjoke.com/"

       headers = {
           "Accept": "application/json"
        }

       response = requests.get(url, headers=headers)

       data = response.json()

       jokes.append(data["joke"])
    return render(request,"home.html",{"jokes":jokes})