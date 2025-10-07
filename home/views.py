from django.shortcuts import render,HttpResponse
from home.models import Contact
from django.contrib import messages

def index(request):
    context ={
       'var1':"This is var1",
    }
    return render(request, 'home/index.html',context)

def about(request):     
   # return HttpResponse("This is about page")
    return render(request, 'home/about.html')
def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        contact = Contact(name=name, email=email, message=message, subject=subject)#, Date=datetime.today())
        def __str__(self):
              return f"{self.name} - {self.email}"

        contact.save()
       # messages.success(request, "Your message has been send.")

        
        
        
    
    return render(request, 'home/contact.html')
def services(request):
   return render(request, 'home/services.html')
   # return HttpResponse("This is services page")

def search(request):
    # Access request to avoid unused variable warning
    user_agent = request.META.get('HTTP_USER_AGENT', 'unknown')
    return HttpResponse(f"This is search page. Your user agent is: {user_agent}")


##########################################################################################################
def view(request):

    # This function can be used to handle specific view logic if needed
    return render(request, 'home/view.html')

def vanilla(request):
    
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/vanilla.html')

def strawberry(request):
    
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/strawberry.html')
def mint(request):
    return render(request,'home/mint.html')

def blueberry(request):
    # This function can be used to handle specific view logic if needed
    return render(request,'home/blueberry.html')
def mango(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/mango.html')  # Replace 'mango.html' with your actual template
def pistachio(request):
    return render(request, 'home/pistachio.html')
def butterscotch(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/butterscotch.html')
def chocolate(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/chocolate.html')  # Replace 'chocolate.html' with your actual template
def cookies_cream(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/cookies_cream.html')



#############################################################################333333
def cart1(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/cart1.html')  # Replace 'cart.html' with your actual template

def cart2(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/cart2.html')  # Replace 'cart.html' with your actual template

def cart3(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/cart3.html')  # Replace 'cart.html' with your actual template

def cart4(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/cart4.html')  # Replace 'cart.html' with your actual template

def cart5(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/cart6.html')  # Replace 'cart.html' with your actual template

def cart6(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/cart6.html')  # Replace 'cart.html' with your actual template
def cart7(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/cart7.html')  # Replace 'cart.html' with your actual template      
def cart8(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/cart8.html')  # Replace 'cart.html' with your actual template
def cart9(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/cart9.html')  # Replace 'cart.html' with your actual template
#####################################################################################################################333333

def cart10(request):
    # This function can be used to handle specific view logic if needed
    return render(request, 'home/cart10.html')  # Replace 'cart.html' with your actual template

############################################################################################
def payment(request):
    # This function can be used to handle specific view logic if needed
     return render(request, 'home/payment.html')  # Replace 'payment.html' with your actual template
#def done(request):
    # This function can be used to handle specific view logic if needed
 #   return render(request, 'home/done.html')  # Replace 'done.html' with your actual template
##########################################################################################3333333


#def pay(request):
 #   return render(request, "pay.html")



from django.shortcuts import redirect, render
import paypalrestsdk

def create_payment(request):
    payment = paypalrestsdk.Payment({
        "intent": "sale",
        "payer": {"payment_method": "paypal"},
        "redirect_urls": {
            "return_url": "http://127.0.0.1:8000/payment/success/",
            "cancel_url": "http://127.0.0.1:8000/payment/cancel/"
        },
        "transactions": [{
            "item_list": {"items": [{
                "name": "Test Product",
                "sku": "001",
                "price": "10.00",
                "currency": "USD",
                "quantity": 1
            }]},
            "amount": {"total": "10.00", "currency": "USD"},
            "description": "Payment demo in sandbox mode"
        }]
    })

    if payment.create():
        for link in payment.links:
            if link.rel == "approval_url":
                # Redirect user to PayPal payment page
                return redirect(link.href)
    else:
        return render(request, "error.html", {"error": payment.error})


def payment_success(request):
    return render(request, "success.html")


def payment_cancel(request):
    return render(request, "cancel.html")
