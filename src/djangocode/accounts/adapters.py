from django.conf import settings
from allauth.account.adapter import DefaultAccountAdapter
from django.http import HttpRequest

class MySocialaccountAdapter(DefaultAccountAdapter):

    def get_login_redirect_url(self, request: HttpRequest):
        # print("[accounts.adapters.MySocialaccountAdapter] Request data from get_login_redirect_url:", request.META)
        path = "/login/{provider}/callback/"
        return  path.format(provider="google") # super().get_login_redirect_url(request)