from django.urls import path,include
from . import views
from . import authview
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('',views.home,name='home' ),
    path('collection/',views.collection,name='collection'),
    path('collection/<str:slug>/',views.collectionview,name='collectionview'),
    path('collection/<str:cate_slug>/<str:prod_slug>/', views.productview, name='productview'),

    path('add_product/',views.add_product,name='add_product'),
    path('my_advert/',views.myadvert,name='my_advert'),
    path('userinfo/',views.userinfo,name='userinfo'),
    path('checkout/',views.checkout,name='checkout'),

    path('product-list',views.productlist,name='productlist'),
    path('searchproduct',views.searchproduct,name='searchproduct'),

    path('register/',authview.register,name='signup'),
    path('login/',authview.loginview,name='login'),
    path('logout/',authview.logoutview,name='logout'),
    path('place-order/', views.placeorder, name='place_order'),

    #reseting password
    path('reset_password/',auth_views.PasswordResetView.as_view(template_name="authentication/passwordreset.html"),name="reset_password"), 
    path('reset_password_sent/',
         auth_views.PasswordResetDoneView.as_view(template_name="authentication/passwordreset_sent.html"),
         name="password_reset_done"),
    path('reset/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(template_name="authentication/passwordreset_form.html"),
         name="password_reset_confirm"),
    path('reset_password_complete/',
         auth_views.PasswordResetCompleteView.as_view(template_name="authentication/passwordreset_done.html"),
         name="password_reset_complete")
]