from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request,'base.html')



def politicalnews(request):
    n1="Australian police say Bondi Beach mass shooting was inspired by Islamic State"
    n2="Trump seeks $10 billion in defamation suit against BBC over editing of January 6 speech"
    n3="Vijay Diwas 2025: PM Modi salutes armed forces; President Murmu pays homage to 1971 war soldiers"
    return render(request,'political.html',{'n1':n1,'n2':n2,'n3':n3})
