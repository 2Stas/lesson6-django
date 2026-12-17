import time

from django.core.cache import cache
from django.http import HttpResponse, HttpResponseBadRequest
from django.urls import resolve


class RequestInfoMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()
        
        print("_________INFO MIDDLEWARE_________")
        print(f"Request Method: {request.method}")
        print(f"Request Path: {request.path}")
        print(f"Request IP Address: {request.META.get('REMOTE_ADDR', 'Unknown')}")
        print(f"Request Start Time: {start_time}")

        response = self.get_response(request)

        end_time = time.time()
        execution_time = end_time - start_time
        print(f"Response Status Code: {response.status_code}")
        print(f"Execution Time: {execution_time:.4f} seconds")
        print("______________________________")

        return response

class UserAgentMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        print("_________USER AGENT INFO_________")
        print(f"Request Method: {request.method}")
        print(f"Request Browser info: {request.META.get('HTTP_USER_AGENT', 'Unknown')}")
        print(f"Request IP Address: {request.META.get('REMOTE_ADDR', 'Unknown')}")
        print("_________________________________")

        response = self.get_response(request)
        return response

class RequestAddressMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        print("_________REQUEST ADDRESS INFO_________")
        if request.path == "/blocked":
            print("Access to this path is blocked.")
            return HttpResponse("Access Denied", status=403)
        response = self.get_response(request)
        print("______________________________________")
        return response

class RequestIPMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        ip_address = request.META.get('REMOTE_ADDR', 'Unknown')
        blocked_ips = ['192.168.1.100', '192.168.1.101']
        if ip_address in blocked_ips:
            print("Access from this IP address is blocked.")
            return HttpResponse("Access Denied", status=403)
        print(f"Request IP Address: {ip_address}")
        response = self.get_response(request)
        return response


class TrackingNumberMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        match = resolve(request.path_info)

        if match and match.url_name in ("parcel_search", "parcel_search_form"):
            tracking_number = match.kwargs.get(
                "parcel_number", request.GET.get("parcel_number", "").strip().upper()
            )
            if not tracking_number:
                return self.get_response(request)

            allowed_characters = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
            if not 10 <= len(tracking_number) <= 16 or any(c not in allowed_characters for c in tracking_number):
                return HttpResponseBadRequest("Invalid tracking number")

        return self.get_response(request)


class RequestRateLimitMiddleware:
    limit = 10
    window_seconds = 60

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        ip_address = request.META.get("REMOTE_ADDR", "unknown")
        cache_key = f"request_rate_limit:{ip_address}"

        if not cache.add(cache_key, 1, timeout=self.window_seconds):
            request_count = cache.incr(cache_key)
            if request_count > self.limit:
                return HttpResponse("Too Many Requests", status=429)

        return self.get_response(request)