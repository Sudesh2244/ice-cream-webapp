from django.urls import path
from home import views

urlpatterns = [
    #tthese are main path
    path("", views.index, name="index"),
    path("home/", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("services/", views.services, name="services"),
    path("search/", views.search, name="search"),

    #this path for ice crem flavors
    path("vanilla/", views.vanilla, name="view"),
    path("strawberry/",views.strawberry,name="strawberry"),
    path("mint/",views.mint,name="mint"),
    path("blueberry/",views.blueberry,name="blueberry"),
    path('mango/', views.mango, name='mango'),
    path('pistachio/',views.pistachio, name='pistachio'),
    path('butterscotch/',views.butterscotch, name='butterscotch'),
    path('chocolate/', views.chocolate, name='chocolate'),
    path('cookies_cream/', views.cookies_cream, name='cokkies_cream'),

    #this path for cart andd payment
    path('cart1/', views.cart1, name='cart1'),
    path('cart2/', views.cart2, name='cart2'),
    path('cart3/', views.cart3, name='cart3'),
    path('cart4/', views.cart4, name='cart4'),
    path('cart5/', views.cart5, name='cart5'),
    path('cart6/', views.cart6, name='cart6'),
    path('cart7/', views.cart7, name='cart7'),
    path('cart8/', views.cart8, name='cart8'),
    path('cart9/', views.cart9, name='cart9'),
    path('cart10/', views.cart10, name='cart10'),


    #this is path for payment and done page
    path('payment/', views.payment, name='payment'),
    #path('done/', views.done, name='done'),  # This is the path for the done page after payment

#this this path of payment 

    # Add other paths as needed
    # path('manage/', views.manage, name='manage'),

     #path("pay/", views.pay, name="pay"),


# Example for manage page
]
