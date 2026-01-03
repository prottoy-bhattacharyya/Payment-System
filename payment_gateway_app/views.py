from django.shortcuts import render, redirect, HttpResponse
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
import requests
import time
import random
from . import store_config

# Create your views here.
def index(request):
    # response = {
    #     'msg': 'Payment Gateway Integration'
    # }
    # return JsonResponse(response)
    if request.method == 'POST':
        amount = request.POST.get('amount')
        trans_id = get_unique_number_str()
        initiate_payment_data = {
            "store_id": store_config.store_id,
            "store_passwd": store_config.store_password,
            "total_amount": amount,
            "currency": "BDT",
            "tran_id": trans_id,
            "success_url": store_config.success_url,
            "fail_url": store_config.fail_url,
            "cancel_url": store_config.cancel_url,
            "ipn_url": store_config.ipn_url,
            "cus_name": "Test Customer",
            "cus_email": "test@example.com",
            "cus_add1": "Test Address",
            "cus_city": "Dhaka",
            "cus_country": "Bangladesh",
            "cus_phone": "01700000000",
            "cus_postcode": "1000",
            "shipping_method": "NO",
            "product_name": "Test Product",
            "product_category": "General",
            "product_profile": "general"
        }
        init_payment_response = call_api(initiate_payment_data)

        print("Init Payment Response:", init_payment_response)
        
        if init_payment_response.get('status') == 'SUCCESS':
            return redirect(init_payment_response.get('GatewayPageURL'))
        else:
            return HttpResponse("Error in payment initiation.")
    
    return render(request, 'payment_gateway_app/index.html')

def call_api(data):
    base_url = store_config.base_url

    response = requests.post(base_url, data=data)
    return response.json()

def get_unique_number_str():
    a = str(time.time())
    a = a.replace('.','')
    a = a + random.randint(1000,9999).__str__()
    return a

@csrf_exempt
def process_payment(request):
    return render(request, 'payment_gateway_app/payment_process.html')

@csrf_exempt
def fail(request):
    return render(request, 'payment_gateway_app/payment_failed.html')

@csrf_exempt
def cancel(request):
    return render(request, 'payment_gateway_app/payment_canceled.html')

@csrf_exempt
def ipn(request):
    if request.method == 'POST':
        payment_data = request.POST
        status = payment_data.get('status')
        tran_id = payment_data.get('tran_id')
        val_id = payment_data.get('val_id')

        print("Payment data:", payment_data)
        if status != 'VALID':
            print(f"Payment Invalid for Transaction: {tran_id}")
            return
        
        validate_payment_response = validate_payment(val_id)

        if validate_payment_response.get('status') != 'VALID':
            print(f"Payment Validation Failed for Transaction: {tran_id}")
            return

        print(f"Payment Validated Successfully for Transaction: {tran_id}")
        return HttpResponse("Payment and validation Success")
        
def validate_payment(val_id):
    validate_url = store_config.validate_url.format(val_id=val_id)
    response = requests.get(validate_url)
    return response.json()
