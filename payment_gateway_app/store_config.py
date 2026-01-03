store_id = "prott69475f2131b89"
store_password = "prott69475f2131b89@ssl"
base_url = "https://sandbox.sslcommerz.com/gwprocess/v4/api.php"
success_url = "https://untallied-mallory-unstoppably.ngrok-free.dev/processing/"
fail_url = "https://untallied-mallory-unstoppably.ngrok-free.dev/fail/"
cancel_url = "https://untallied-mallory-unstoppably.ngrok-free.dev/cancel/"
ipn_url = "https://untallied-mallory-unstoppably.ngrok-free.dev/ipn/"
validate_url = f"https://sandbox.sslcommerz.com/validator/api/validationserverAPI.php?val_id={{val_id}}&store_id={store_id}&store_passwd={store_password}&format=json"

initiate_payment_response = {
    "status": "SUCCESS",
    "failedreason": "",
    "sessionkey": "64097623059CE639D6B42543BF53A316",
    "gw": {
        "visa": "city_visa,ebl_visa,visacard",
        "master": "city_master,ebl_master,mastercard",
        "amex": "city_amex,amexcard",
        "othercards": "qcash,fastcash",
        "internetbanking": "city,abbank,bankasia,ibbl,mtbl,tapnpay,eblsky,instapay,pmoney,woori,modhumoti,fsibl",
        "mobilebanking": "dbblmobilebanking,bkash,nagad,abbank,ibbl,tap,upay,okaywallet,cellfine,mcash"
    },
    "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtml.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=",
    "directPaymentURLBank": "",
    "directPaymentURLCard": "",
    "directPaymentURL": "",
    "redirectGatewayURLFailed": "",
    "GatewayPageURL": "https://sandbox.sslcommerz.com/EasyCheckOut/testcde64097623059ce639d6b42543bf53a316",
    "storeBanner": "https://sandbox.sslcommerz.com/stores/logos/demoLogo.png",
    "storeLogo": "https://sandbox.sslcommerz.com/stores/logos/demoLogo.png",
    "store_name": "Demo",
    "desc": [
        {
            "name": "AMEX",
            "type": "amex",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/amex.png",
            "gw": "amexcard",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=amexcard"
        },
        {
            "name": "VISA",
            "type": "visa",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/visa.png",
            "gw": "visacard",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=visavard"
        },
        {
            "name": "MASTER",
            "type": "master",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/master.png",
            "gw": "mastercard",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=mastercard"
        },
        {
            "name": "AMEX-City Bank",
            "type": "amex",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/amex.png",
            "gw": "city_amex",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=city_amex"
        },
        {
            "name": "QCash",
            "type": "othercards",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/qcash.png",
            "gw": "qcash",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=qcash"
        },
        {
            "name": "Fast Cash",
            "type": "othercards",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/fastcash.png",
            "gw": "fastcash"
        },
        {
            "name": "bKash",
            "type": "mobilebanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/bkash.png",
            "gw": "bkash",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=bkash"
        },
        {
            "name": "Nagad",
            "type": "mobilebanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/nagad.png",
            "gw": "nagad",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=nagad"
        },
        {
            "name": "DBBL Mobile Banking",
            "type": "mobilebanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/dbblmobilebank.png",
            "gw": "dbblmobilebanking",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=dbblmobilebanking"
        },
        {
            "name": "AB Direct",
            "type": "mobilebanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/abbank.png",
            "gw": "abbank",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=abbank"
        },
        {
            "name": "AB Direct",
            "type": "internetbanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/abbank.png",
            "gw": "abbank",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=abbank"
        },
        {
            "name": "IBBL",
            "type": "internetbanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/ibbl.png",
            "gw": "ibbl",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=ibbl"
        },
        {
            "name": "Citytouch",
            "type": "internetbanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/citytouch.png",
            "gw": "city",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=city"
        },
        {
            "name": "MTBL",
            "type": "internetbanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/mtbl.png",
            "gw": "mtbl",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=mtbl"
        },
        {
            "name": "Bank Asia",
            "type": "internetbanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/bankasia.png",
            "gw": "bankasia",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=bankasia"
        },
        {
            "name": "VISA-Eastern Bank Limited",
            "type": "visa",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/visa.png",
            "gw": "ebl_visa",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=ebl_visa"
        },
        {
            "name": "MASTER-Eastern Bank Limited",
            "type": "master",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/master.png",
            "gw": "ebl_master",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=ebl_master"
        },
        {
            "name": "VISA-City Bank",
            "type": "visa",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/visa.png",
            "gw": "city_visa",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=city_visa"
        },
        {
            "name": "MASTER-City bank",
            "type": "master",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/master.png",
            "gw": "city_master",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=city_master"
        },
        {
            "name": "TAP",
            "type": "mobilebanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/tap.png",
            "gw": "mobilemoney",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=mobilemoney"
        },
        {
            "name": "upay",
            "type": "mobilebanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/upay.png",
            "gw": "upay",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=upay"
        },
        {
            "name": "okaywallet",
            "type": "mobilebanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/okwallet.png",
            "gw": "okaywallet",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=okaywallet"
        },
        {
            "name": "cellfine",
            "type": "mobilebanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/cellfin.png",
            "gw": "cellfine",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=cellfine"
        },
        {
            "name": "mcash",
            "type": "mobilebanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/ibblmobile.png",
            "gw": "ibbl_m",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=ibbl_m"
        },
        {
            "name": "tapnpay",
            "type": "internetbanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/tapnpay.png",
            "gw": "tapnpay",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=tapnpay"
        },
        {
            "name": "eblsky",
            "type": "internetbanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/eblsky.png",
            "gw": "eblsky",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=eblsky"
        },
        {
            "name": "instapay",
            "type": "internetbanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/instapay.png",
            "gw": "instapay",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=instapay"
        },
        {
            "name": "pmoney",
            "type": "internetbanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/pmoney.png",
            "gw": "pmoney",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=pmoney"
        },
        {
            "name": "woori",
            "type": "internetbanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/woori.png",
            "gw": "woori",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=woori"
        },
        {
            "name": "modhumoti",
            "type": "internetbanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/modhumoti.png",
            "gw": "modhumoti",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=modhumoti"
        },
        {
            "name": "fsibl",
            "type": "internetbanking",
            "logo": "https://sandbox.sslcommerz.com/gwprocess/v4/image/gw/FsiblCloudLogo.png",
            "gw": "fsibl",
            "r_flag": "1",
            "redirectGatewayURL": "https://sandbox.sslcommerz.com/gwprocess/v4/bankgw/indexhtmlOTP.php?mamount=1000.00&ssl_id=2601021522341Gpn3xkHhe2zkfH&Q=REDIRECT&SESSIONKEY=64097623059CE639D6B42543BF53A316&tran_type=success&cardname=fsibl"
        }
    ],
    "is_direct_pay_enable": "0"
}

payment_success_response = {
    'amount': ['500.00'], 
    'bank_tran_id': ['2512276473202P5YhPBAGetWNh'], 
    'base_fair': ['0.00'], 
    'card_brand': ['MOBILEBANKING'], 
    'card_issuer': ['Nagad'], 
    'card_issuer_country': ['Bangladesh'], 
    'card_issuer_country_code': ['BD'], 
    'card_no': [''], 
    'card_sub_brand': ['Classic'], 
    'card_type': ['NAGAD-Nagad'], 
    'currency': ['BDT'], 
    'currency_amount': ['500.00'], 
    'currency_rate': ['1.0000'], 
    'currency_type': ['BDT'], 
    'error': [''], 
    'risk_level': ['0'],
    'risk_title': ['Safe'], 
    'status': ['VALID'], 
    'store_amount': ['487.50'], 
    'store_id': ['prott69475f2131b89'], 
    'tran_date': ['2025-12-27 06:47:17'], 
    'tran_id': ['176679643775613931269'],
    'val_id': ['251227647326ryRS5mG1rzlmDg'], 
    'value_a': [''], 
    'value_b': [''], 
    'value_c': [''], 
    'value_d': [''], 
    'verify_sign': ['d0c92f6dacc6b16469439e185a76e133'], 
    'verify_sign_sha2': ['ce705c5d089b0e6d572e29e391ff3fca5e3f0d79ffaf45e372eaf55673c78b34'], 
    'verify_key': ['amount,bank_tran_id,base_fair,card_brand,card_issuer,card_issuer_country,card_issuer_country_code,card_no,card_sub_brand,card_type,currency,currency_amount,currency_rate,currency_type,error,risk_level,risk_title,status,store_amount,store_id,tran_date,tran_id,val_id,value_a,value_b,value_c,value_d']
}



valid_payment_response = {
    "status": "VALID",
    "tran_date": "2025-12-27 06:47:17",
    "tran_id": "176679643775613931269",
    "val_id": "251227647326ryRS5mG1rzlmDg",
    "amount": "500.00",
    "store_amount": "487.5",
    "currency": "BDT",
    "bank_tran_id": "2512276473202P5YhPBAGetWNh",
    "card_type": "NAGAD-Nagad",
    "card_no": "",
    "card_issuer": "Nagad",
    "card_brand": "MOBILEBANKING",
    "card_category": "MOBILE",
    "card_sub_brand": "",
    "card_issuer_country": "Bangladesh",
    "card_issuer_country_code": "BD",
    "currency_type": "BDT",
    "currency_amount": "500.00",
    "currency_rate": "1.0000",
    "base_fair": "0.00",
    "value_a": "",
    "value_b": "",
    "value_c": "",
    "value_d": "",
    "emi_instalment": "0",
    "emi_amount": "0.00",
    "emi_description": "",
    "emi_issuer": "Nagad",
    "account_details": "",
    "risk_title": "Safe",
    "risk_level": "0",
    "discount_percentage": "0",
    "discount_amount": "0.00",
    "discount_remarks": "",
    "APIConnect": "DONE",
    "validated_on": "2026-01-02 15:20:28",
    "gw_version": "",
    "offer_avail": 1,
    "card_ref_id": "dc1da4f52669828139e81ef5eb0f48a5a99ea054a131e00a562887d455417dd915",
    "isTokeizeSuccess": 0,
    "campaign_code": ""
}