from django.shortcuts import render, HttpResponse

def root(request):
    # request.method
    # request.headers
    # request.cookies
    # if request.method == 'POST':
    #     a = Product()
    #     Product.save()
    # elif request.method == 'GET':
    #     return render('', {'products':Products.objects.all()})
    test = request.GET['test']